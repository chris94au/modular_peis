import pytest
import responses
from ai_analysis_engine.adapters.ollama_provider import OllamaProvider
from ai_analysis_engine.adapters.openai_provider import OpenAICompatibleProvider
from ai_analysis_engine.exceptions import AIAnalysisProviderError

@responses.activate
def test_ollama_provider_success():
    responses.add(
        responses.POST,
        "http://localhost:11434/api/generate",
        json={"response": "Ollama Antwort"},
        status=200
    )

    provider = OllamaProvider(base_url="http://localhost:11434", model="llama3")
    result = provider.generate("Hallo")
    assert result == "Ollama Antwort"

@responses.activate
def test_ollama_provider_error():
    responses.add(
        responses.POST,
        "http://localhost:11434/api/generate",
        status=500
    )

    provider = OllamaProvider(base_url="http://localhost:11434")
    with pytest.raises(AIAnalysisProviderError):
        provider.generate("Hallo")

@responses.activate
def test_openai_provider_success():
    responses.add(
        responses.POST,
        "http://localhost:8000/v1/chat/completions",
        json={"choices": [{"message": {"content": "OpenAI Antwort"}}]},
        status=200
    )

    provider = OpenAICompatibleProvider(endpoint_url="http://localhost:8000/v1/chat/completions")
    result = provider.generate("Hallo")
    assert result == "OpenAI Antwort"
