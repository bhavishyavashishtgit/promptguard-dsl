# PromptGuard DSL v1.0 preparation

Status: release-candidate source prepared; not published, tagged, pushed, or deployed.

## A. Repository

- [x] Existing project and tracked structure audited.
- [x] Architecture, setup, and project status documented.
- [x] Existing safe/failing fixture behavior preserved.
- [x] Backend and frontend versions aligned at 1.0.0.

## B. Language and security engine

- [x] Parser validation, empty-suite handling, duplicate declarations/checks, and line-numbered errors covered.
- [x] Grammar and supported checks documented.
- [!] Path traversal, Windows absolute/drive paths, file-size, and UTF-8 tests pass; creating a symlink was denied by this Windows environment, so the symlink integration test was skipped.
- [x] Reports include fixtures, UTC timestamp, duration, engine version, counts, and per-check evidence without fixture contents.
- [x] Marker-check limitations documented.

## C. Backend

- [x] FastAPI startup, `/api/health`, `/api/run`, request validation, CORS, and sanitized I/O errors tested.
- [x] API error reports use HTTP 422 for invalid DSL/request and generic HTTP 500 for fixture I/O failures.

## D. Frontend

- [x] Local playground uses FastAPI; the Pages build is explicitly simulated and makes no backend calls.
- [x] Safe/failing samples, error results, evidence, and JSON report Blob/download link verified in-browser. The browser harness did not expose a native download event.
- [x] Responsive layout checked at 390px with no horizontal overflow.
- [x] Production build passes.

## E. Quality assurance

- [x] Final backend/API suite: 27 passed, 1 skipped.
- [x] Final frontend production build passes.
- [x] Local browser integration verified safe PASS, failing FAIL, and 422 parser error displays.
- [x] GitHub Actions YAML parses; `git diff --check` passes.
- [x] Windows Application Control investigated without bypasses: root `.venv` Python and the standalone pytest launcher are blocked; `backend\.venv\Scripts\python.exe -m pytest` runs. The `py` launcher is unavailable.

## F. Documentation and developer experience

- [x] README and Windows setup commands updated.
- [x] LANGUAGE_SPEC, GRAMMAR, CONTRIBUTING, CHANGELOG, and SECURITY added.
- [x] MIT license added; no LICENSE was present in the tracked repository at audit time.
- [x] Existing screenshots retained and linked.

## G. Release preparation

- [x] Version consistency and GitHub Pages workflow checked; workflow now runs backend tests and builds the demo frontend before deployment.
- [x] Draft release title, description, and `v1.0.0` tag recommendation prepared in CHANGELOG.md.
- [x] Readiness and limitations reviewed. The API is local-only; GitHub Pages shows simulated output. No Python package artifact is claimed because installable CLI and packaged fixture-data layout are not implemented.
- [ ] Public release approved by the owner.
- [ ] Release published (requires explicit approval; not attempted).

## Remaining caveats

- The symlink escape test could not execute because symlink creation was denied by the Windows environment; static path traversal/drive checks passed, and the implementation resolves candidate paths before containment checks.
- GitHub Actions and actual Pages deployment were not run from this local session. No push, tag, or deployment was attempted.
