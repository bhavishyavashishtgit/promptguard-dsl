# Contributing

Thanks for helping improve PromptGuard DSL. The project is an educational fixture-based testing language, not a general AI security scanner.

## Development setup

1. Install Python 3.11+ and Node.js 22+.
2. From the repository root, create the backend environment, install the API/test dependencies, and install the core package from the checkout:

   ```powershell
   python -m venv backend\.venv
   backend\.venv\Scripts\python.exe -m pip install -r backend\requirements.txt
   backend\.venv\Scripts\python.exe -m pip install .
   ```

3. Start the API and playground in separate terminals:

   ```powershell
   backend\.venv\Scripts\python.exe -m uvicorn main:app --app-dir backend --reload
   Set-Location frontend
   npm ci
   npm run dev
   ```

The core distribution is named `promptguard-dsl`, imports as `promptguard_dsl`, and provides the `promptguard` CLI. Installing it does not install FastAPI or Uvicorn; those are included in `backend\requirements.txt` for the local API. The GitHub Pages build runs in simulated demo mode and does not use a hosted API.

## Checks before a pull request

From the repository root:

```powershell
backend\.venv\Scripts\python.exe -m pytest backend -v
Set-Location frontend
npm ci
npm run build
```

Add focused tests for behavior changes. Keep fixture examples synthetic and small. Do not add credentials, real user/model data, or claims that marker-based checks provide comprehensive security detection.

## Pull requests

- Describe the behavior change and its user-facing impact.
- Include tests and documentation updates for directly affected behavior.
- Keep changes focused and preserve the fixture-only, no-model-call design.
- Do not publish, tag, deploy, or change public release state without maintainer approval.
