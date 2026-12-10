"""Compatibility imports for the pre-packaging interpreter path."""

from promptguard_dsl.interpreter import (
    DSLParseError,
    MAX_FIXTURE_BYTES,
    MAX_SOURCE,
    Program,
    SAMPLES,
    SUPPORTED_CHECKS,
    _read_sample,
    parse,
    run,
    safe_sample_path,
)

__all__ = [
    "DSLParseError",
    "MAX_FIXTURE_BYTES",
    "MAX_SOURCE",
    "Program",
    "SAMPLES",
    "SUPPORTED_CHECKS",
    "_read_sample",
    "parse",
    "run",
    "safe_sample_path",
]
