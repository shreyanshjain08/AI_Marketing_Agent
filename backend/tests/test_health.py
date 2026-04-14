"""
Integration tests for the /health endpoint.

These hit the actual FastAPI app (with a test DB) but mock the LLM.
"""

import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch, AsyncMock


@pytest.fixture
def client():
    """Create a TestClient using the FastAPI app."""
    with patch("app.services.llm_service.ChatOllama"):
        from app.main import app
        with TestClient(app) as c:
            yield c


class TestHealthEndpoint:

    def test_health_returns_200(self, client):
        with patch(
            "app.services.llm_service.OllamaLLMService.health_check",
            new_callable=AsyncMock,
            return_value={"status": "connected", "model": "llama3.1:8b"},
        ):
            resp = client.get("/health")
        assert resp.status_code == 200

    def test_health_contains_expected_keys(self, client):
        with patch(
            "app.services.llm_service.OllamaLLMService.health_check",
            new_callable=AsyncMock,
            return_value={"status": "connected", "model": "llama3.1:8b"},
        ):
            data = client.get("/health").json()
        assert "status" in data
        assert "database" in data
        assert "llm" in data

    def test_root_returns_200(self, client):
        resp = client.get("/")
        assert resp.status_code == 200
        assert "version" in resp.json()
