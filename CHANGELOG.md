# Changelog

## 1.0.0 — release candidate preparation (not published)

- Hardened fixture path validation, including Windows drive/absolute paths, traversal segments, and resolved symlink escapes.
- Enforced a 100 KB read limit and valid UTF-8 for fixtures.
- Added line-numbered empty-suite and duplicate-check diagnostics.
- Added UTC execution timestamp, duration, engine version, and input/output fixture references to reports without embedding fixture contents.
- Added sanitized HTTP 422 validation reports and API tests for health, execution, validation, and CORS.
- Connected local frontend development to the FastAPI service while keeping the GitHub Pages deployment explicitly in simulated demo mode.
- Added language, grammar, security, contribution, setup, and release documentation.

This is preparation only. No GitHub release, tag, push, or deployment has been performed.

### Draft GitHub release

- **Title:** PromptGuard DSL v1.0.0
- **Recommended tag:** `v1.0.0` on `main`
- **Description:** First release of PromptGuard DSL, an educational fixture-based language and playground for deterministic marker checks. Includes the Python interpreter, FastAPI API, React/Vite playground, structured JSON evidence, synthetic fixtures, tests, and language/security documentation. Results are limited to configured markers and do not establish overall AI security.
- **Publication state:** Draft text only; publication requires maintainer approval.
