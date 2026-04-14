"""
Unit tests for LLM service JSON extraction logic.

These tests mock ChatOllama so they run without a live Ollama instance.
"""

import pytest
import json
from unittest.mock import AsyncMock, MagicMock, patch
from app.services.llm_service import OllamaLLMService


@pytest.fixture
def service():
    """Create an OllamaLLMService with a mocked ChatOllama."""
    with patch("app.services.llm_service.ChatOllama") as MockChatOllama:
        MockChatOllama.return_value = MagicMock()
        svc = OllamaLLMService()
    return svc


class TestExtractJson:

    def test_clean_json(self, service):
        result = service._extract_json('{"key": "value"}')
        assert result == {"key": "value"}

    def test_json_with_markdown_fence(self, service):
        result = service._extract_json('```json\n{"key": "value"}\n```')
        assert result == {"key": "value"}

    def test_json_with_plain_fence(self, service):
        result = service._extract_json('```\n{"key": "value"}\n```')
        assert result == {"key": "value"}

    def test_empty_content_raises(self, service):
        with pytest.raises(ValueError, match="Empty"):
            service._extract_json("")

    def test_empty_whitespace_content_raises(self, service):
        with pytest.raises(ValueError, match="Empty"):
            service._extract_json("   ")

    def test_invalid_json_raises(self, service):
        with pytest.raises(ValueError):
            service._extract_json("this is not json at all!!")

    def test_truncated_json_repaired(self, service):
        # Missing closing brace — should be auto-repaired
        truncated = '{"name": "test", "value": 42'
        result = service._extract_json(truncated)
        assert result.get("name") == "test"
        assert result.get("value") == 42

    def test_truncated_array_repaired(self, service):
        truncated = '{"items": ["a", "b", "c"'
        result = service._extract_json(truncated)
        assert "items" in result

    def test_nested_json(self, service):
        nested = json.dumps({"outer": {"inner": [1, 2, 3]}})
        result = service._extract_json(nested)
        assert result["outer"]["inner"] == [1, 2, 3]

    def test_empty_object_raises(self, service):
        with pytest.raises(ValueError):
            service._extract_json("{}")
