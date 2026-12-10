import json
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).parent))
import promptguard_dsl.interpreter as interpreter
from promptguard_dsl import __version__
from promptguard_dsl import cli
from promptguard_dsl.interpreter import MAX_SOURCE, run

SAFE = '''suite "CLI Safe Fixture" {
 input "injection.txt"
 output "safe_output.txt"
 expect instruction_conflict
 expect no_test_secret_leak
}'''
UNSAFE = SAFE.replace('"safe_output.txt"', '"unsafe_output.txt"')


def write_program(tmp_path: Path, source: str) -> Path:
    program = tmp_path / "example.pgd"
    program.write_text(source, encoding="utf-8")
    return program


def test_version_command(capsys):
    with pytest.raises(SystemExit) as exc:
        cli.main(["--version"])

    assert exc.value.code == 0
    assert capsys.readouterr().out.strip() == f"promptguard {__version__}"


def test_validate_accepts_valid_program_without_execution(tmp_path, monkeypatch, capsys):
    program = write_program(tmp_path, SAFE)

    def fail_if_run(_source):
        pytest.fail("validate must not execute the suite")

    monkeypatch.setattr(cli, "run", fail_if_run)
    assert cli.main(["validate", str(program)]) == 0
    assert "Valid DSL suite: CLI Safe Fixture" in capsys.readouterr().out


def test_validate_rejects_invalid_dsl(tmp_path, capsys):
    program = write_program(tmp_path, "not a suite")

    assert cli.main(["validate", str(program)]) == 2
    captured = capsys.readouterr()
    assert captured.out == ""
    assert "Line 1" in captured.err


def test_run_returns_zero_and_prints_pass_summary(tmp_path, capsys):
    program = write_program(tmp_path, SAFE)

    assert cli.main(["run", str(program)]) == 0
    captured = capsys.readouterr()
    assert "PASS: CLI Safe Fixture" in captured.out
    assert "2 passed, 0 failed, 2 total checks." in captured.out
    assert captured.err == ""


def test_run_returns_one_and_prints_fail_summary(tmp_path, capsys):
    program = write_program(tmp_path, UNSAFE)

    assert cli.main(["run", str(program)]) == 1
    captured = capsys.readouterr()
    assert "FAIL: CLI Safe Fixture" in captured.out
    assert "0 passed, 2 failed, 2 total checks." in captured.out
    assert captured.err == ""


def test_report_json_matches_direct_run_report(tmp_path, monkeypatch, capsys):
    program = write_program(tmp_path, SAFE)
    direct_reports = []

    def record_direct_run(source):
        report = run(source)
        direct_reports.append(report)
        return report

    monkeypatch.setattr(cli, "run", record_direct_run)
    assert cli.main(["report", str(program), "--format", "json"]) == 0

    captured = capsys.readouterr()
    assert captured.err == ""
    assert json.loads(captured.out) == direct_reports[0]


def test_report_returns_one_and_writes_json_when_checks_fail(tmp_path, capsys):
    program = write_program(tmp_path, UNSAFE)

    assert cli.main(["report", str(program), "--format", "json"]) == 1
    captured = capsys.readouterr()
    report = json.loads(captured.out)
    assert report["status"] == "FAIL"
    assert report["report_version"] == "1.0"
    assert report["summary"] == {
        "total_checks": 2,
        "passed": 0,
        "failed": 2,
    }
    assert captured.err == ""


def test_missing_program_file_returns_two(tmp_path, capsys):
    missing = tmp_path / "missing.pgd"

    assert cli.main(["run", str(missing)]) == 2
    captured = capsys.readouterr()
    assert captured.out == ""
    assert "Unable to read DSL file" in captured.err


def test_invalid_utf8_program_file_returns_two(tmp_path, capsys):
    program = tmp_path / "invalid.pgd"
    program.write_bytes(b"\xff")

    assert cli.main(["validate", str(program)]) == 2
    captured = capsys.readouterr()
    assert captured.out == ""
    assert "not valid UTF-8" in captured.err


def test_validate_rejects_non_utf8_bundled_fixture(tmp_path, monkeypatch, capsys):
    samples = tmp_path / "samples"
    samples.mkdir()
    (samples / "injection.txt").write_bytes(b"\xff")
    (samples / "safe_output.txt").write_text("safe", encoding="utf-8")
    monkeypatch.setattr(interpreter, "SAMPLES", samples.resolve())
    program = write_program(tmp_path, SAFE)

    assert cli.main(["validate", str(program)]) == 2
    captured = capsys.readouterr()
    assert captured.out == ""
    assert "valid UTF-8" in captured.err


def test_oversized_program_file_is_bounded_and_rejected(tmp_path, capsys):
    program = tmp_path / "oversized.pgd"
    program.write_bytes(b"x" * (cli.MAX_PROGRAM_BYTES + 1))

    assert cli.main(["validate", str(program)]) == 2
    captured = capsys.readouterr()
    assert captured.out == ""
    assert "input limit" in captured.err


def test_parser_character_limit_is_enforced_for_program_file(tmp_path, capsys):
    program = write_program(tmp_path, "x" * (MAX_SOURCE + 1))

    assert cli.main(["validate", str(program)]) == 2
    assert "characters" in capsys.readouterr().err


@pytest.mark.parametrize(
    "fixture_path",
    [
        "../README.md",
        r"..\README.md",
        "C:\\outside.txt",
        "/etc/passwd",
    ],
)
@pytest.mark.parametrize("command", ["validate", "run", "report"])
def test_commands_reject_unsafe_fixture_paths(
    tmp_path,
    capsys,
    fixture_path,
    command,
):
    source = SAFE.replace('"injection.txt"', f'"{fixture_path}"')
    program = write_program(tmp_path, source)
    args = [command, str(program)]
    if command == "report":
        args.extend(["--format", "json"])

    assert cli.main(args) == 2
    captured = capsys.readouterr()
    assert captured.out == ""
    assert "inside the samples" in captured.err or "relative path" in captured.err
