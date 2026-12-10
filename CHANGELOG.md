# Changelog

## 1.1.0 — Unreleased

- Migrated the interpreter into the installable `promptguard_dsl` package and bundled its sample fixtures as package data.
- Added the `promptguard` CLI for version display, validation, execution, and JSON reports, reusing the existing interpreter.
- Kept the legacy `promptguard` import path as a compatibility shim for existing API and source-checkout integrations.
- Added package CI for backend tests, wheel and sdist validation, isolated installed-wheel CLI checks, and artifact retention.
- Added tag-triggered PyPI publishing through GitHub Actions Trusted Publishing (OIDC); publication has not been performed.

## 1.0.0 — GitHub Release published

- Hardened fixture path validation, including Windows drive/absolute paths, traversal segments, and resolved symlink escapes.
- Enforced a 100 KB read limit and valid UTF-8 for fixtures.
- Added line-numbered empty-suite and duplicate-check diagnostics.
- Added UTC execution timestamp, duration, engine version, and input/output fixture references to reports without embedding fixture contents.
- Added sanitized HTTP 422 validation reports and API tests for health, execution, validation, and CORS.
- Connected local frontend development to the FastAPI service while keeping the GitHub Pages deployment explicitly in simulated demo mode.
- Added language, grammar, security, contribution, setup, and release documentation.

### GitHub release

- **Title:** PromptGuard DSL v1.0.0
- **Tag:** `v1.0.0` on `main`
- **Description:** First release of PromptGuard DSL, an educational fixture-based language and playground for deterministic marker checks. Includes the Python interpreter, FastAPI API, React/Vite playground, structured JSON evidence, synthetic fixtures, tests, and language/security documentation. Results are limited to configured markers and do not establish overall AI security.
- **Publication state:** Published on GitHub. Publication to PyPI has not been confirmed.
