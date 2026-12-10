from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from starlette.requests import Request
from pydantic import BaseModel, Field

from promptguard import __version__
from promptguard.interpreter import run, DSLParseError

app = FastAPI(
    title="PromptGuard DSL API",
    version=__version__,
    description=(
        "An educational DSL interpreter for reproducible "
        "AI-security fixture tests."
    ),
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)


class RunRequest(BaseModel):
    source: str = Field(min_length=1, max_length=10000, strict=True)


def error_report(message: str) -> dict:
    return {
        "report_version": "1.0",
        "status": "ERROR",
        "error": message,
        "summary": {
            "total_checks": 0,
            "passed": 0,
            "failed": 0,
        },
        "checks": [],
        "notice": "The program could not be evaluated.",
    }


@app.exception_handler(RequestValidationError)
async def handle_request_validation_error(
    _request: Request,
    _exc: RequestValidationError,
) -> JSONResponse:
    return JSONResponse(
        status_code=422,
        content=error_report(
            "Invalid request. Provide a non-empty DSL source under 10,000 characters."
        ),
    )


@app.get("/api/health")
def health():
    return {
        "status": "ok",
        "project": "PromptGuard DSL",
        "version": __version__,
    }


@app.post("/api/run")
def run_program(request: RunRequest):
    try:
        return run(request.source)

    except DSLParseError as exc:
        return JSONResponse(status_code=422, content=error_report(str(exc)))

    except OSError:
        return JSONResponse(
            status_code=500,
            content=error_report("Could not read the requested sample fixture."),
        )
