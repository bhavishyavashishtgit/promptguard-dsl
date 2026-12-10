from pathlib import Path
import sys

from fastapi.testclient import TestClient

sys.path.insert(0, str(Path(__file__).parent))
from main import app

client = TestClient(app)
SAFE = '''suite "API Safe Fixture" {
    input "injection.txt"
    output "safe_output.txt"
    expect instruction_conflict
}'''


def test_health_endpoint_reports_current_version():
    response = client.get("/api/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "project": "PromptGuard DSL",
        "version": "1.0.0",
    }


def test_run_endpoint_returns_structured_execution_report():
    response = client.post("/api/run", json={"source": SAFE})

    assert response.status_code == 200
    assert response.json()["status"] == "PASS"
    assert response.json()["summary"]["total_checks"] == 1
    assert response.json()["execution"]["engine_version"] == "1.0.0"


def test_invalid_dsl_returns_422_without_internal_details():
    response = client.post("/api/run", json={"source": "not a suite"})

    assert response.status_code == 422
    assert response.json()["status"] == "ERROR"
    assert "Line 1" in response.json()["error"]
    assert "traceback" not in response.text.lower()


def test_fixture_traversal_returns_422():
    source = SAFE.replace('"injection.txt"', '"../../backend/main.py"')
    response = client.post("/api/run", json={"source": source})

    assert response.status_code == 422
    assert "inside the samples" in response.json()["error"]


def test_fixture_io_error_returns_sanitized_500(monkeypatch):
    def fail_read(_source):
        raise OSError("private filesystem detail")

    monkeypatch.setattr("main.run", fail_read)
    response = client.post("/api/run", json={"source": SAFE})

    assert response.status_code == 500
    assert response.json()["status"] == "ERROR"
    assert "private filesystem detail" not in response.text


def test_malformed_request_returns_sanitized_validation_error():
    response = client.post("/api/run", json={"source": "x" * 10001})

    assert response.status_code == 422
    assert response.json()["status"] == "ERROR"
    assert "xxx" not in response.text


def test_cors_allows_only_the_local_playground_origin():
    allowed = client.options(
        "/api/run",
        headers={
            "Origin": "http://localhost:5173",
            "Access-Control-Request-Method": "POST",
            "Access-Control-Request-Headers": "content-type",
        },
    )
    denied = client.options(
        "/api/run",
        headers={
            "Origin": "https://example.invalid",
            "Access-Control-Request-Method": "POST",
        },
    )

    assert allowed.headers["access-control-allow-origin"] == "http://localhost:5173"
    assert "access-control-allow-origin" not in denied.headers
