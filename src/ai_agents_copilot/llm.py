from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass
class LLMResult:
    text: str
    provider: str


class GeminiClient:
    """Small adapter around Google's Gen AI SDK.

    The import is intentionally lazy so the project still runs in demo mode
    when dependencies or API keys are unavailable.
    """

    def __init__(self, api_key: str | None = None, model: str | None = None) -> None:
        self.api_key = api_key or os.getenv("GOOGLE_API_KEY")
        self.model = model or os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
        self._client = None

    @property
    def is_configured(self) -> bool:
        return bool(self.api_key)

    def generate(self, prompt: str) -> LLMResult:
        if not self.is_configured:
            raise RuntimeError("GOOGLE_API_KEY is not configured.")

        try:
            from google import genai
        except ImportError as exc:
            raise RuntimeError("Install google-genai to use Gemini.") from exc

        if self._client is None:
            self._client = genai.Client(api_key=self.api_key)

        response = self._client.models.generate_content(
            model=self.model,
            contents=prompt,
        )
        return LLMResult(text=response.text or "", provider=f"gemini:{self.model}")

