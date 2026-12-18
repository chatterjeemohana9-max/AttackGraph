
from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def valid_request():

    return {
        "source": "internet",
        "target": "db-server",
        "max_depth": 8,
        "max_paths": 50,
    }


def test_health():

    response = client.get("/api/health")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"
    assert response.json()["mode"] == "demo"


def test_network():

    response = client.get("/api/network")

    assert response.status_code == 200

    data = response.json()

    assert len(data["network"]["nodes"]) == 10
    assert len(data["network"]["edges"]) == 12

    assert data["entry_points"] == ["internet"]
    assert data["critical_assets"] == ["db-server"]


def test_analysis_success():

    response = client.post(
        "/api/analysis/paths",
        json=valid_request(),
    )

    assert response.status_code == 200

    data = response.json()

    assert data["total_paths"] == 5
    assert data["truncated"] is False

    assert data["paths"][0]["score"] == 81.0
    assert data["paths"][0]["level"] == "high"

    assert len(
        data["paths"][0]["mitigations"]
    ) == 3


def test_analysis_invalid_source():

    payload = valid_request()
    payload["source"] = "unknown-node"

    response = client.post(
        "/api/analysis/paths",
        json=payload,
    )

    assert response.status_code == 400


def test_analysis_invalid_target():

    payload = valid_request()
    payload["target"] = "unknown-node"

    response = client.post(
        "/api/analysis/paths",
        json=payload,
    )

    assert response.status_code == 400


def test_invalid_depth():

    payload = valid_request()
    payload["max_depth"] = 100

    response = client.post(
        "/api/analysis/paths",
        json=payload,
    )

    assert response.status_code == 422


def test_invalid_path_limit():

    payload = valid_request()
    payload["max_paths"] = 1000

    response = client.post(
        "/api/analysis/paths",
        json=payload,
    )

    assert response.status_code == 422


def test_missing_field():

    payload = valid_request()
    del payload["source"]

    response = client.post(
        "/api/analysis/paths",
        json=payload,
    )

    assert response.status_code == 422


def test_unexpected_field():

    payload = valid_request()
    payload["unexpected"] = True

    response = client.post(
        "/api/analysis/paths",
        json=payload,
    )

    assert response.status_code == 422


def test_non_entry_source():

    payload = valid_request()
    payload["source"] = "web-portal"

    response = client.post(
        "/api/analysis/paths",
        json=payload,
    )

    assert response.status_code == 400


def test_noncritical_target():

    payload = valid_request()
    payload["target"] = "web-portal"

    response = client.post(
        "/api/analysis/paths",
        json=payload,
    )

    assert response.status_code == 400


def test_same_source_and_target():

    payload = valid_request()
    payload["target"] = "internet"

    response = client.post(
        "/api/analysis/paths",
        json=payload,
    )

    assert response.status_code == 400


def test_no_paths_within_depth():

    payload = valid_request()
    payload["max_depth"] = 1

    response = client.post(
        "/api/analysis/paths",
        json=payload,
    )

    assert response.status_code == 200
    assert response.json()["total_paths"] == 0
    assert response.json()["paths"] == []


def test_truncated_analysis():

    payload = valid_request()
    payload["max_paths"] = 1

    response = client.post(
        "/api/analysis/paths",
        json=payload,
    )

    assert response.status_code == 200
    assert response.json()["total_paths"] == 1
    assert response.json()["truncated"] is True


def test_cors_allowed_origin():

    response = client.get(
        "/api/health",
        headers={
            "Origin": "http://localhost:5173"
        },
    )

    assert response.headers[
        "access-control-allow-origin"
    ] == "http://localhost:5173"


def test_cors_disallowed_origin():

    response = client.get(
        "/api/health",
        headers={
            "Origin": "https://example.invalid"
        },
    )

    assert (
        "access-control-allow-origin"
        not in response.headers
    )


def test_cors_post_preflight():

    response = client.options(
        "/api/analysis/paths",
        headers={
            "Origin": "http://127.0.0.1:5173",
            "Access-Control-Request-Method": "POST",
            "Access-Control-Request-Headers": "content-type",
        },
    )

    assert response.status_code == 200

    assert response.headers[
        "access-control-allow-origin"
    ] == "http://127.0.0.1:5173"
