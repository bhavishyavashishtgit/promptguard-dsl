# Contributing

Thanks for helping improve PromptGuard DSL. The project is an educational fixture-based testing language, not a general AI security scanner.

## Development setup

1. Install Python 3.11+ and Node.js 22+.
2. From the repository root, create and populate the backend environment:

   ```powershell
   python -m venv backend\.venv
   backend\.venv\Scripts\python.exe -m pip install -r backend\requirements.txt
   ```

3. Start the API and playground in separate terminals:

   ```powershell
   backend\.venv\Scripts\python.exe -m uvicorn main:app --app-dir backend --reload
   Set-Location frontend
   npm ci
   npm run dev
   ```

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
