from abc import ABC, abstractmethod

class LLMProvider(ABC):
    """Abstrakte Schnittstelle für LLM-Infrastruktur-Adapter."""

    @abstractmethod
    def generate(self, prompt: str, system_prompt: str | None = None) -> str:
        """Generiert eine Textantwort basierend auf Prompt und optionalem System-Prompt."""
        pass
