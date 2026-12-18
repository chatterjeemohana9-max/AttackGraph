"""Tests for custom network import and defensive analysis."""

import json
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


@pytest.fixture
def network():
    """Load a fresh fictional network for every test."""

    sample_path = (
        Path(__file__).resolve().parents[2]
        / "examples"
        / "sample_network.json"
    )

    return json.loads(
        sample_path.read_text(encoding="utf-8")
    )


def analysis_payload(network):
    return {
        "network": network,
        "request": {
            "source": "external",
            "target": "student-db",
            "max_depth": 8,
            "max_paths": 50,
        },
    }


# ==========================================
# NETWORK IMPORT TESTS
# ==========================================


# Test 1
def test_valid_network_import(network):

    response = client.post(
        "/api/network/import",
        json=network,
    )

    assert response.status_code == 200

    data = response.json()

    assert data["network"]["name"] == (
        "Fictional College Network"
    )

    assert len(data["network"]["nodes"]) == 3
    assert len(data["network"]["edges"]) == 2

    assert data["entry_points"] == ["external"]
    assert data["critical_assets"] == ["student-db"]
    assert data["disclaimer"]


# Test 2
def test_duplicate_node_ids(network):

    network["nodes"].append(
        network["nodes"][0].copy()
    )

    response = client.post(
        "/api/network/import",
        json=network,
    )

    assert response.status_code == 422


# Test 3
def test_unknown_edge_source(network):

    network["edges"][0]["source"] = "unknown-node"

    response = client.post(
        "/api/network/import",
        json=network,
    )

    assert response.status_code == 422


# Test 4
def test_unknown_edge_target(network):

    network["edges"][0]["target"] = "unknown-node"

    response = client.post(
        "/api/network/import",
        json=network,
    )

    assert response.status_code == 422


# Test 5
def test_self_loop_edge(network):

    network["edges"][0]["target"] = (
        network["edges"][0]["source"]
    )

    response = client.post(
        "/api/network/import",
        json=network,
    )

    assert response.status_code == 422


# Test 6
def test_invalid_criticality(network):

    network["nodes"][0]["criticality"] = 6

    response = client.post(
        "/api/network/import",
        json=network,
    )

    assert response.status_code == 422


# Test 7
def test_invalid_weakness_severity(network):

    network["nodes"][1]["weaknesses"][0]["severity"] = 0

    response = client.post(
        "/api/network/import",
        json=network,
    )

    assert response.status_code == 422


# Test 8
def test_missing_network_name(network):

    del network["name"]

    response = client.post(
        "/api/network/import",
        json=network,
    )

    assert response.status_code == 422


# Test 9
def test_unexpected_network_field(network):

    network["unexpected"] = True

    response = client.post(
        "/api/network/import",
        json=network,
    )

    assert response.status_code == 422


# Test 10
def test_empty_network(network):

    network["nodes"] = []
    network["edges"] = []

    response = client.post(
        "/api/network/import",
        json=network,
    )

    assert response.status_code == 422


# Test 11
def test_invalid_node_id(network):

    network["nodes"][0]["id"] = "Invalid Node!"

    response = client.post(
        "/api/network/import",
        json=network,
    )

    assert response.status_code == 422


# Test 12
def test_network_node_limit(network):

    network["nodes"] = [
        {
            "id": f"node-{i}",
            "label": f"Node {i}",
            "type": "device",
            "criticality": 1,
        }
        for i in range(201)
    ]

    network["edges"] = []

    response = client.post(
        "/api/network/import",
        json=network,
    )

    assert response.status_code == 422


# ==========================================
# CUSTOM NETWORK ANALYSIS TESTS
# ==========================================


# Test 13
def test_custom_analysis_success(network):

    response = client.post(
        "/api/analysis/custom",
        json=analysis_payload(network),
    )

    assert response.status_code == 200

    data = response.json()

    assert data["source"] == "external"
    assert data["target"] == "student-db"

    assert data["total_paths"] == 1
    assert data["truncated"] is False

    path = data["paths"][0]

    assert path["path"] == [
        "external",
        "college-portal",
        "student-db",
    ]

    assert path["hops"] == 2
    assert path["score"] == pytest.approx(83.5)
    assert path["level"] == "high"

    assert path["max_severity"] == 4
    assert path["target_criticality"] == 5

    assert len(path["mitigations"]) == 2


# Test 14
def test_custom_analysis_unknown_source(network):

    payload = analysis_payload(network)
    payload["request"]["source"] = "unknown-node"

    response = client.post(
        "/api/analysis/custom",
        json=payload,
    )

    assert response.status_code == 400


# Test 15
def test_custom_analysis_unknown_target(network):

    payload = analysis_payload(network)
    payload["request"]["target"] = "unknown-node"

    response = client.post(
        "/api/analysis/custom",
        json=payload,
    )

    assert response.status_code == 400


# Test 16
def test_custom_analysis_non_entry_source(network):

    payload = analysis_payload(network)
    payload["request"]["source"] = "college-portal"

    response = client.post(
        "/api/analysis/custom",
        json=payload,
    )

    assert response.status_code == 400


# Test 17
def test_custom_analysis_noncritical_target(network):

    payload = analysis_payload(network)
    payload["request"]["target"] = "college-portal"

    response = client.post(
        "/api/analysis/custom",
        json=payload,
    )

    assert response.status_code == 400


# Test 18
def test_custom_analysis_invalid_depth(network):

    payload = analysis_payload(network)
    payload["request"]["max_depth"] = 100

    response = client.post(
        "/api/analysis/custom",
        json=payload,
    )

    assert response.status_code == 422


# Test 19
def test_custom_analysis_no_available_path(network):

    network["edges"] = []

    response = client.post(
        "/api/analysis/custom",
        json=analysis_payload(network),
    )

    assert response.status_code == 200

    data = response.json()

    assert data["total_paths"] == 0
    assert data["paths"] == []


# Test 20
def test_custom_analysis_invalid_network(network):

    network["nodes"][0]["criticality"] = 100

    response = client.post(
        "/api/analysis/custom",
        json=analysis_payload(network),
    )

    assert response.status_code == 422