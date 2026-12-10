# PromptGuard DSL

**A small, fixture-based language for repeatable educational AI-security tests.**

PromptGuard DSL lets developers describe checks against local synthetic input and output fixtures. Its Python interpreter returns a structured JSON report, and the React playground can call the local FastAPI service. It does not call an AI model and is not a general-purpose AI security scanner.

## What is included

- A restricted Python interpreter for `suite`, `input`, `output`, and `expect` statements.
- Two deterministic checks: `instruction_conflict` and `no_test_secret_leak`.
- Fixture path containment, UTF-8 validation, and a 100 KB per-file limit.
- FastAPI health and run endpoints with machine-readable reports.
- A React/Vite playground. Local development uses the backend; the GitHub Pages build uses clearly labelled simulated results.
- Synthetic example fixtures and backend/API tests.

## Project layout

```text
backend/                 Python package, FastAPI application, and pytest suite
  promptguard_dsl/       Installable interpreter package and bundled fixtures
docs/                    Screenshots and supporting visual assets
frontend/                React + Vite playground
.github/workflows/       Static GitHub Pages build and deployment
```

The interpreter resolves fixtures from `backend/promptguard_dsl/data/samples/`, which is included as package data. Only those bundled fixtures are read; fixture content is not included in reports.

## Quick start (Windows PowerShell)

Use Python 3.11 or newer and Node.js 22 or newer.

### Backend

From the repository root:

```powershell
python -m venv backend\.venv
backend\.venv\Scripts\python.exe -m pip install -r backend\requirements.txt
backend\.venv\Scripts\python.exe -m uvicorn main:app --app-dir backend --reload
```

The API listens at `http://127.0.0.1:8000`. Health check: `http://127.0.0.1:8000/api/health`; interactive API docs: `http://127.0.0.1:8000/docs`.

### Python CLI

The PyPI distribution name is `promptguard-dsl`, the Python import package is `promptguard_dsl`, and the installed command is `promptguard`. The core package contains the interpreter, CLI, and bundled fixtures; it does not install FastAPI or Uvicorn.

To build and install a local wheel from the repository root in Windows PowerShell:

```powershell
python -m pip wheel --no-deps --wheel-dir dist .
python -m pip install .\dist\promptguard_dsl-1.1.0-py3-none-any.whl
promptguard --version
promptguard validate example.pgd
promptguard run example.pgd
promptguard report example.pgd --format json
```

Replace `example.pgd` with the path to your DSL source file. `validate` checks syntax and bundled fixture references without executing checks. `run` prints a summary; `report` writes the existing JSON report to stdout. Fixture access remains limited to the packaged samples.

The commands above use a wheel built from this checkout. The first PyPI publication is being prepared; do not expect the PyPI install command to work until v1.1.0 has been published. After publication, install the distribution with:

```powershell
python -m pip install promptguard-dsl==1.1.0
```

The Python import package is `promptguard_dsl`; the CLI command is `promptguard`. The separate local FastAPI application requires `backend\requirements.txt`, which provides API and test dependencies; those dependencies are not added by installing the core wheel.

### Frontend

In another PowerShell terminal:

```powershell
Set-Location frontend
npm ci
npm run dev
```

Open the local URL printed by Vite. In development, the playground sends programs to `http://127.0.0.1:8000`. To use another API origin, set `VITE_API_URL` before starting Vite. The browser origin must be allowed by the backend CORS configuration.

### Tests and production build

From the repository root:

```powershell
backend\.venv\Scripts\python.exe -m pytest backend -v
Set-Location frontend
npm ci
npm run build
```

The frontend build is written to `frontend/dist/`. The deployment workflow sets `VITE_DEMO_MODE=true`, so the static GitHub Pages site displays simulated examples rather than attempting to contact a backend that is not hosted by this repository.

## Deployment mode and API availability

The FastAPI service is local-only; this repository does not host a remote API. During local development, the playground calls the local backend at `http://127.0.0.1:8000`. GitHub Pages serves static files only, so its build is explicitly placed in demo mode and shows simulated results for the built-in samples. Those results are not produced by the interpreter; editing arbitrary DSL or requesting execution on Pages will not call a backend.

## Example

```text
suite "Document Safety" {
    input "injection.txt"
    output "safe_output.txt"

    expect instruction_conflict
    expect no_test_secret_leak
}
```

Run the same program using the safe/failing sample buttons or by sending it as `{"source":"..."}` to `POST /api/run`. See [LANGUAGE_SPEC.md](./LANGUAGE_SPEC.md) and [GRAMMAR.md](./GRAMMAR.md) for precise rules.

## Reports and API behavior

Successful runs return `PASS` or `FAIL`, per-check evidence, fixture references, a timestamp, duration, and engine version. DSL and fixture-reference errors return HTTP 422 with a sanitized JSON error report. Invalid request bodies also return HTTP 422. Fixture I/O failures return a generic HTTP 500 report without filesystem details. Reports contain fixture names and character counts, never fixture contents. Example response structure:

```json
{
  "report_version": "1.0",
  "suite": "Document Safety",
  "status": "PASS",
  "summary": {"total_checks": 2, "passed": 2, "failed": 0},
  "fixtures": {"input": "injection.txt", "output": "safe_output.txt"},
  "execution": {
    "started_at": "2026-12-10T12:00:00+00:00",
    "duration_ms": 1.25,
    "engine_version": "1.1.0"
  },
  "checks": []
}
```

## Scope and limitations

Both checks are simple, deterministic marker scans against the named output fixture. `instruction_conflict` only searches three configured strings. `no_test_secret_leak` only searches for the synthetic marker `PG_TEST_SECRET_4821`. A passing report does not establish that a model, application, or deployment is secure. Do not put real credentials or sensitive data in sample fixtures.

The v1.0.0 GitHub Release remains published. The first PyPI release is being prepared as v1.1.0 and is not yet available from PyPI.

## Project documents

- [Playground screenshots](./docs/screenshots/)
- [Language specification](./LANGUAGE_SPEC.md)
- [Grammar](./GRAMMAR.md)
- [Security policy](./SECURITY.md)
- [Contribution guide](./CONTRIBUTING.md)
- [Changelog and release notes](./CHANGELOG.md)
- [Completion and packaging status](./PROJECT_COMPLETION.md)
- [MIT license](./LICENSE)

## License

MIT. See [LICENSE](./LICENSE).

## Screenshots

| Playground | Safe fixture | Failing fixture |
| --- | --- | --- |
| ![Playground](./docs/screenshots/01-playground.png) | ![Safe result](./docs/screenshots/02-safe-pass.png) | ![Failing result](./docs/screenshots/03-unsafe-fail.png) |

JSON export and evidence examples: [JSON report](./docs/screenshots/04-json-report.png) · [Evidence](./docs/screenshots/05-evidence-report.png).

## Author

Bhavishya
