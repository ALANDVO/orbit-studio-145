"""Tests for orbit-studio-145 FastAPI skeleton."""

from fastapi.testclient import TestClient
from server import app

client = TestClient(app)


def test_health():
    """GET /health returns 200 with status ok."""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"
    assert data["version"] == "0.1.0"


def test_mcp_status():
    """GET /status returns JSON status for plugin consumers."""
    response = client.get("/status")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "running"
    assert data["service"] == "orbit-studio-145"
    assert data["version"] == "0.1.0"
    assert "/health" in data["endpoints"]
    assert "/status" in data["endpoints"]


def test_root():
    """GET / returns basic info."""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "orbit-studio-145"
    assert data["version"] == "0.1.0"
