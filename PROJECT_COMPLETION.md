# PromptGuard DSL v1.1.0 publication preparation

Status: preparing the first PyPI publication as v1.1.0. The v1.0.0 GitHub Release and tag remain unchanged. No v1.1.0 release or publication has been performed.

## A. Repository

- [x] Existing project and tracked structure audited.
- [x] Architecture, setup, and project status documented.
- [x] Existing safe/failing fixture behavior preserved.
- [x] Backend and frontend versions aligned at 1.1.0.
- [x] Phase 1: installable `promptguard-dsl` distribution and `promptguard_dsl` import package created without duplicating the interpreter.
- [x] Sample fixtures moved into package data and resolved from the installed package.

## B. Language and security engine

- [x] Parser validation, empty-suite handling, duplicate declarations/checks, and line-numbered errors covered.
- [x] Grammar and supported checks documented.
- [!] Path traversal, Windows absolute/drive paths, file-size, and UTF-8 tests pass; creating a symlink was denied by this Windows environment, so the symlink integration test was skipped.
- [x] Reports include fixtures, UTC timestamp, duration, engine version, counts, and per-check evidence without fixture contents.
- [x] Marker-check limitations documented.

## C. Backend

- [x] FastAPI startup, `/api/health`, `/api/run`, request validation, CORS, and sanitized I/O errors tested.
- [x] API error reports use HTTP 422 for invalid DSL/request and generic HTTP 500 for fixture I/O failures.
- [x] Phase 2: `promptguard` CLI provides version, validate, run, and JSON report commands using the shared interpreter.
- [x] Core package remains dependency-free; the FastAPI API remains a separate local application.

## D. Frontend

- [x] Local playground uses FastAPI; the Pages build is explicitly simulated and makes no backend calls.
- [x] Safe/failing samples, error results, evidence, and JSON report Blob/download link verified in-browser. The browser harness did not expose a native download event.
- [x] Responsive layout checked at 390px with no horizontal overflow.
- [x] Production build passes.

## E. Quality assurance

- [x] Backend suite after package and CLI work: 53 passed, 1 skipped.
- [x] Final frontend production build passes.
- [x] Local browser integration verified safe PASS, failing FAIL, and 422 parser error displays.
- [x] GitHub Actions YAML parses; `git diff --check` passes.
- [x] Windows Application Control investigated without bypasses: root `.venv` Python and the standalone pytest launcher are blocked; `backend\.venv\Scripts\python.exe -m pytest` runs. The `py` launcher is unavailable.

## F. Documentation and developer experience

- [x] README and Windows setup commands updated.
- [x] LANGUAGE_SPEC, GRAMMAR, CONTRIBUTING, CHANGELOG, and SECURITY added.
- [x] MIT license added; no LICENSE was present in the tracked repository at audit time.
- [x] Existing screenshots retained and linked.
- [x] Local wheel installation and conditional PyPI installation instructions documented.

## G. v1.1.0 release preparation

- [x] The v1.0.0 GitHub Release remains published; its existing tag is unchanged.
- [x] Package, API, frontend, test, and documentation version references updated to 1.1.0.
- [x] Tag-triggered PyPI Trusted Publishing workflow prepared with OIDC and a dedicated `pypi` environment.
- [ ] First PyPI publication of v1.1.0 (not performed).
- [ ] v1.1.0 GitHub tag/release (not created).
- [x] Local FastAPI API and GitHub Pages simulated demo are documented separately.

## Remaining caveats

- The symlink escape test could not execute because symlink creation was denied by the Windows environment; static path traversal/drive checks passed, and the implementation resolves candidate paths before containment checks.
- Configure the PyPI Trusted Publisher for this repository and `publish-pypi.yml`, and create the GitHub `pypi` environment before the first tagged release.
- `python -m build` and `twine check` may be unavailable locally; the publishing workflow installs these tools in CI.
