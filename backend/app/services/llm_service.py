"""
LLM Service — supports Gemini (default) and Ollama (local fallback).

Switch provider via LLM_PROVIDER env var: "gemini" or "ollama"
"""

import json
import asyncio
import logging
from typing import Union

try:
    from json_repair import repair_json
    _HAS_JSON_REPAIR = True
except ImportError:
    _HAS_JSON_REPAIR = False

from langchain_core.messages import SystemMessage, HumanMessage
from ..config import settings

logger = logging.getLogger(__name__)

_MAX_LOG_CHARS = 400


class _BaseLLMService:
    """Shared JSON extraction + retry logic for all providers."""

    max_retries = 3

    async def generate(
        self,
        system_prompt: str,
        user_prompt: str,
        response_format: str = "json",
    ) -> Union[dict, str]:
        last_error: Exception | None = None

        for attempt in range(self.max_retries):
            try:
                messages = [SystemMessage(content=system_prompt)]
                if user_prompt:
                    suffix = (
                        "\n\nIMPORTANT: Respond with valid JSON only, no markdown."
                        if response_format == "json" else ""
                    )
                    messages.append(HumanMessage(content=user_prompt + suffix))
                else:
                    messages.append(HumanMessage(content=(
                        "Generate the output as valid JSON only, no markdown."
                        if response_format == "json" else "Generate the output."
                    )))

                response = await self.llm.ainvoke(messages)
                content: str = response.content
                logger.info("LLM response received | attempt=%d length=%d", attempt + 1, len(content))

                if response_format == "json":
                    return self._extract_json(content)
                return {"text": content}

            except Exception as exc:
                last_error = exc
                logger.warning("LLM attempt %d/%d failed | error=%s", attempt + 1, self.max_retries, str(exc)[:200])
                if attempt < self.max_retries - 1:
                    await self._backoff(attempt)

        raise RuntimeError(f"LLM generation failed after {self.max_retries} attempts: {last_error}")

    async def health_check(self) -> dict:
        try:
            result = await self.generate(
                system_prompt="You are a health-check assistant.",
                user_prompt='Reply with exactly: {"status": "ok"}',
                response_format="json",
            )
            ok = isinstance(result, dict) and result.get("status") == "ok"
            return {"status": "connected" if ok else "degraded", "model": self.model}
        except Exception as exc:
            logger.error("LLM health check failed: %s", exc)
            return {"status": "error", "detail": str(exc), "model": self.model}

    def _extract_json(self, content: str) -> dict:
        if not content or not content.strip():
            raise ValueError("Empty response from LLM.")

        text = content.strip()
        for fence in ("```json", "```JSON", "```"):
            if text.startswith(fence):
                text = text[len(fence):]
                break
        if text.endswith("```"):
            text = text[:-3]
        text = text.strip()

        try:
            parsed = json.loads(text)
            if not parsed:
                raise ValueError("Parsed JSON is empty.")
            return parsed
        except json.JSONDecodeError as primary_err:
            logger.warning("Primary JSON parse failed | error=%s | snippet=%s", str(primary_err), text[:_MAX_LOG_CHARS])

        if _HAS_JSON_REPAIR:
            try:
                repaired = repair_json(text, return_objects=True)
                if repaired:
                    logger.info("JSON repaired successfully via json-repair.")
                    return repaired
            except Exception as repair_err:
                logger.warning("json-repair failed: %s", repair_err)

        open_braces = text.count("{") - text.count("}")
        open_brackets = text.count("[") - text.count("]")
        fixed = text
        if open_brackets > 0:
            fixed += "]" * open_brackets
        if open_braces > 0:
            fixed += "}" * open_braces

        try:
            parsed = json.loads(fixed)
            logger.info("JSON fixed via brace-counting heuristic.")
            return parsed
        except json.JSONDecodeError as final_err:
            logger.error("All JSON repair strategies failed | error=%s | content=%s", final_err, text[:_MAX_LOG_CHARS])
            raise ValueError(f"Invalid JSON after all repair attempts: {final_err}") from final_err

    @staticmethod
    async def _backoff(attempt: int) -> None:
        wait = min(2 ** attempt, 16)
        logger.info("Backing off for %ds before retry...", wait)
        await asyncio.sleep(wait)


class GeminiLLMService(_BaseLLMService):
    """Wrapper around Google Gemini API via langchain-google-genai."""

    def __init__(self):
        from langchain_google_genai import ChatGoogleGenerativeAI
        self.model = settings.GEMINI_MODEL
        self.llm = ChatGoogleGenerativeAI(
            model=self.model,
            google_api_key=settings.GEMINI_API_KEY,
            temperature=0.7,
            max_output_tokens=4096,
        )
        logger.info("GeminiLLMService initialized | model=%s", self.model)


class GroqLLMService(_BaseLLMService):
    """Wrapper around Groq API via langchain-groq."""

    def __init__(self):
        from langchain_groq import ChatGroq
        self.model = settings.GROQ_MODEL
        self.llm = ChatGroq(
            api_key=settings.GROQ_API_KEY,
            model=self.model,
            temperature=0.7,
            max_tokens=4096,
        )
        logger.info("GroqLLMService initialized | model=%s", self.model)


class OllamaLLMService(_BaseLLMService):
    """Wrapper around local Ollama instance."""

    def __init__(self):
        from langchain_ollama import ChatOllama
        self.model = settings.OLLAMA_MODEL
        self.llm = ChatOllama(
            model=self.model,
            base_url=settings.OLLAMA_BASE_URL,
            temperature=0.7,
            num_predict=4096,
        )
        logger.info("OllamaLLMService initialized | model=%s | base_url=%s", self.model, settings.OLLAMA_BASE_URL)


def _create_llm_service() -> _BaseLLMService:
    provider = settings.LLM_PROVIDER.lower()
    if provider == "gemini":
        return GeminiLLMService()
    elif provider == "groq":
        return GroqLLMService()
    elif provider == "ollama":
        return OllamaLLMService()
    else:
        raise ValueError(f"Unknown LLM_PROVIDER: '{provider}'. Use 'gemini', 'groq', or 'ollama'.")


# Module-level singleton
llm_service = _create_llm_service()
