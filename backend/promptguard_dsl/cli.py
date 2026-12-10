"""Command-line interface for the PromptGuard DSL interpreter."""

import argparse
import json
from pathlib import Path
import sys

from promptguard_dsl import __version__
from promptguard_dsl.interpreter import (
    DSLParseError,
    MAX_SOURCE,
    Program,
    _read_sample,
    parse,
    run,
)

MAX_PROGRAM_BYTES = MAX_SOURCE * 4


class CLIInputError(ValueError):
    """Raised when a DSL source file cannot be safely read."""


def _read_program(path: Path) -> str:
    try:
        with path.open("rb") as program_file:
            contents = program_file.read(MAX_PROGRAM_BYTES + 1)
    except (OSError, ValueError):
        raise CLIInputError(f"Unable to read DSL file: {path}") from None

    if len(contents) > MAX_PROGRAM_BYTES:
        raise CLIInputError(
            f"DSL file exceeds the {MAX_PROGRAM_BYTES}-byte input limit."
        )

    try:
        return contents.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise CLIInputError(
            f"DSL file is not valid UTF-8 at byte offset {exc.start}."
        ) from exc


def _validate_program(source: str) -> Program:
    program = parse(source)
    _read_sample(program.input_path)
    _read_sample(program.output_path)
    return program


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="promptguard",
        description="Validate and run PromptGuard DSL programs.",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )
    commands = parser.add_subparsers(dest="command", required=True)

    validate_parser = commands.add_parser(
        "validate",
        help="parse a DSL file and validate its bundled fixture references",
    )
    validate_parser.add_argument("program", type=Path)

    run_parser = commands.add_parser(
        "run",
        help="execute a DSL file and print a PASS/FAIL summary",
    )
    run_parser.add_argument("program", type=Path)

    report_parser = commands.add_parser(
        "report",
        help="execute a DSL file and print its report",
    )
    report_parser.add_argument("program", type=Path)
    report_parser.add_argument(
        "--format",
        choices=("json",),
        default="json",
        help="report format (currently only json)",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    arguments = _build_parser().parse_args(argv)

    try:
        source = _read_program(arguments.program)

        if arguments.command == "validate":
            program = _validate_program(source)
            print(f"Valid DSL suite: {program.name}")
            return 0

        report = run(source)
    except (CLIInputError, DSLParseError, OSError) as exc:
        print(f"promptguard: {exc}", file=sys.stderr)
        return 2

    if arguments.command == "report":
        json.dump(report, sys.stdout, indent=2, ensure_ascii=False)
        sys.stdout.write("\n")
    else:
        summary = report["summary"]
        print(f"{report['status']}: {report['suite']}")
        print(
            f"{summary['passed']} passed, {summary['failed']} failed, "
            f"{summary['total_checks']} total checks."
        )
        for check in report["checks"]:
            print(f"  {check['status']}: {check['check']} - {check['message']}")

    return 1 if report["status"] == "FAIL" else 0
