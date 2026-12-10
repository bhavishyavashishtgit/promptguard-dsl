"""PromptGuard DSL package metadata."""

__version__ = "1.0.0"

from .interpreter import DSLParseError, Program, parse, run, safe_sample_path

__all__ = [
    "DSLParseError",
    "Program",
    "__version__",
    "parse",
    "run",
    "safe_sample_path",
]
