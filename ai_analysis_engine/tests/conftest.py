import pytest
from ai_analysis_engine.interfaces.llm_provider import LLMProvider

class MockTestLLMProvider(LLMProvider):
    """Rein test-interne Test-Stub-Implementierung, die nicht im Produktivcode liegt."""
    def __init__(self, json_response: str):
        self.json_response = json_response

    def generate(self, prompt: str, system_prompt: str | None = None) -> str:
        return self.json_response
