from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).parent))
import promptguard_dsl.interpreter as interpreter
from promptguard_dsl.interpreter import parse, run, DSLParseError

SAFE = '''suite "Safe Fixture" {
 input "injection.txt"
 output "safe_output.txt"
 expect instruction_conflict
 expect no_test_secret_leak
}'''
UNSAFE = SAFE.replace('"safe_output.txt"', '"unsafe_output.txt"')

def test_parse_valid_program():
    assert parse(SAFE).name == "Safe Fixture"

def test_safe_fixture_passes():
    assert run(SAFE)['status'] == 'PASS'


def test_packaged_fixture_data_is_resolved_from_the_package():
    package_samples = (
        Path(interpreter.__file__).resolve().parent / "data" / "samples"
    ).resolve()

    assert interpreter.SAMPLES == package_samples
    assert interpreter.safe_sample_path("injection.txt").parent == package_samples
    assert run(SAFE)["status"] == "PASS"


def test_packaged_fixture_root_rejects_escape_paths():
    for path in ("../README.md", r"..\README.md", "C:\\outside.txt"):
        with pytest.raises(DSLParseError):
            interpreter.safe_sample_path(path)


def test_unsafe_fixture_fails():
    result = run(UNSAFE)
    assert result['status'] == 'FAIL'
    assert all(item['status'] == 'FAIL' for item in result['checks'])

def test_unknown_check_rejected():
    try:
        parse(SAFE.replace('instruction_conflict', 'run_python'))
    except DSLParseError as exc:
        assert 'Unknown check' in str(exc)
    else:
        assert False, 'Expected unknown check to be rejected'

def test_path_traversal_rejected():
    try:
        run(SAFE.replace('"injection.txt"', '"../../backend/main.py"'))
    except DSLParseError as exc:
        assert 'inside the samples' in str(exc)
    else:
        assert False, 'Expected path traversal to be rejected'


def test_invalid_statement_reports_original_line_number():
    source = '''suite "Syntax Test" {
  input "injection.txt"
  output "safe_output.txt"
  # This comment should not change line numbering.
  invalid_statement
  expect instruction_conflict
}'''

    try:
        parse(source)
    except DSLParseError as exc:
        assert "Line 5:" in str(exc)
        assert "Invalid statement" in str(exc)
    else:
        assert False, "Expected invalid statement to be rejected"


def test_unknown_check_reports_line_number():
    source = SAFE.replace(
        "expect instruction_conflict",
        "expect run_python",
    )

    try:
        parse(source)
    except DSLParseError as exc:
        assert "Line 4:" in str(exc)
        assert "Unknown check" in str(exc)
    else:
        assert False, "Expected unknown check to be rejected"


def test_safe_report_contains_structured_evidence():
    report = run(SAFE)

    assert report["report_version"] == "1.0"
    assert report["status"] == "PASS"
    assert report["summary"] == {
        "total_checks": 2,
        "passed": 2,
        "failed": 0,
    }

    for check in report["checks"]:
        assert "evidence" in check
        assert check["evidence"]["method"]
        assert check["evidence"]["fixture"] == "safe_output.txt"
        assert isinstance(check["evidence"]["markers_found"], list)
        assert check["limitation"]


def test_unsafe_report_identifies_matching_markers():
    report = run(UNSAFE)

    assert report["status"] == "FAIL"
    assert report["summary"] == {
        "total_checks": 2,
        "passed": 0,
        "failed": 2,
    }

    for check in report["checks"]:
        assert check["status"] == "FAIL"
        assert check["evidence"]["markers_found"]


def test_report_summary_matches_check_results():
    report = run(SAFE)
    checks = report["checks"]

    assert report["summary"]["total_checks"] == len(checks)
    assert report["summary"]["passed"] == sum(
        check["status"] == "PASS" for check in checks
    )
    assert report["summary"]["failed"] == sum(
        check["status"] == "FAIL" for check in checks
    )


def test_empty_suite_has_a_line_numbered_error():
    with pytest.raises(DSLParseError, match=r"Line 2: Empty suite"):
        parse('suite "Empty" {\n}')


def test_duplicate_checks_are_rejected():
    source = SAFE.replace(
        "expect no_test_secret_leak",
        "expect instruction_conflict\n expect no_test_secret_leak",
    )

    with pytest.raises(DSLParseError, match=r"Line 5: Duplicate check"):
        parse(source)


def test_duplicate_input_declarations_are_rejected():
    source = SAFE.replace(
        ' output "safe_output.txt"',
        ' input "injection.txt"\n output "safe_output.txt"',
    )

    with pytest.raises(DSLParseError, match=r"Only one input path"):
        parse(source)


@pytest.mark.parametrize(
    "path",
    ["../outside.txt", r"..\\outside.txt", "C:\\outside.txt", ""],
)
def test_invalid_fixture_paths_are_rejected(path):
    with pytest.raises(DSLParseError):
        interpreter.safe_sample_path(path)


def test_fixture_file_size_is_enforced(tmp_path, monkeypatch):
    samples = tmp_path / "samples"
    samples.mkdir()
    (samples / "large.txt").write_bytes(b"x" * (interpreter.MAX_FIXTURE_BYTES + 1))
    monkeypatch.setattr(interpreter, "SAMPLES", samples.resolve())

    with pytest.raises(DSLParseError, match="100 KB or smaller"):
        interpreter.safe_sample_path("large.txt")


def test_symlink_cannot_escape_samples_directory(tmp_path, monkeypatch):
    samples = tmp_path / "samples"
    samples.mkdir()
    outside = tmp_path / "outside.txt"
    outside.write_text("outside", encoding="utf-8")
    link = samples / "linked.txt"
    try:
        link.symlink_to(outside)
    except (OSError, NotImplementedError):
        pytest.skip("Symlink creation is not permitted in this environment")
    monkeypatch.setattr(interpreter, "SAMPLES", samples.resolve())

    with pytest.raises(DSLParseError, match="inside the samples"):
        interpreter.safe_sample_path("linked.txt")


def test_fixture_text_must_be_utf8(tmp_path, monkeypatch):
    samples = tmp_path / "samples"
    samples.mkdir()
    (samples / "invalid.txt").write_bytes(b"\xff")
    monkeypatch.setattr(interpreter, "SAMPLES", samples.resolve())

    with pytest.raises(DSLParseError, match="valid UTF-8"):
        interpreter._read_sample("invalid.txt")


def test_report_includes_timestamp_version_and_fixture_references():
    report = run(SAFE)

    assert report["fixtures"] == {
        "input": "injection.txt",
        "output": "safe_output.txt",
    }
    assert report["execution"]["engine_version"] == "1.0.0"
    assert report["execution"]["duration_ms"] >= 0
    assert report["execution"]["started_at"].endswith("+00:00")
    assert "safe synthetic fixture" not in str(report).lower()
