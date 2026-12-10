# PromptGuard DSL v1.0.0 completion and packaging status

Status: the v1.0.0 GitHub Release is published. Phase 1 package migration and Phase 2 CLI implementation are complete. PyPI publication has not been confirmed.

## A. Repository

- [x] Existing project and tracked structure audited.
- [x] Architecture, setup, and project status documented.
- [x] Existing safe/failing fixture behavior preserved.
- [x] Backend and frontend versions aligned at 1.0.0.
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
- [x] Package installation and CLI commands documented; PyPI installation is not advertised.

## G. Release and packaging status

- [x] Version consistency and GitHub Pages workflow checked; workflow now runs backend tests and builds the demo frontend before deployment.
- [x] v1.0.0 GitHub Release published.
- [x] Wheel and source distribution built and inspected; installed-wheel CLI verified outside the repository checkout.
- [x] Local FastAPI API and GitHub Pages simulated demo are documented separately.
- [ ] PyPI publication: not confirmed; no PyPI publication is claimed.

## Remaining caveats

- The symlink escape test could not execute because symlink creation was denied by the Windows environment; static path traversal/drive checks passed, and the implementation resolves candidate paths before containment checks.
- `python -m build` and `twine check` were unavailable in the audit environment; wheel and sdist builds succeeded through the existing setuptools backend.
