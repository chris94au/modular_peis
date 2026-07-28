import httpx

from tenacity import (
    retry,
    retry_if_exception_type,
    stop_after_attempt,
    wait_exponential
)

from ai_analysis_engine.interfaces.llm_provider import LLMProvider
from ai_analysis_engine.exceptions import AIAnalysisProviderError


class OllamaProvider(LLMProvider):
    """
    Infrastruktur-Adapter für lokale Ollama-Instanzen.

    Eigenschaften:
    - HTTPX Client
    - automatische Retries bei Netzwerkproblemen
    - strukturierte Fehlerabbildung
    - JSON-Modus für deterministische LLM-Ausgabe
    """

    def __init__(
        self,
        base_url: str = "http://localhost:11434",
        model: str = "llama3",
        timeout: float = 30.0
    ):
        self.base_url = base_url.rstrip("/")
        self.model = model

        self.timeout = httpx.Timeout(
            timeout
        )


    @retry(
        retry=retry_if_exception_type(
            (
                httpx.TimeoutException,
                httpx.ConnectError
            )
        ),
        stop=stop_after_attempt(3),
        wait=wait_exponential(
            multiplier=1,
            min=1,
            max=5
        )
    )
    def generate(
        self,
        prompt: str,
        system_prompt: str | None = None
    ) -> str:

        url = f"{self.base_url}/api/generate"


        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False,
            "format": "json"
        }


        if system_prompt:
            payload["system"] = system_prompt


        try:

            with httpx.Client(
                timeout=self.timeout
            ) as client:

                response = client.post(
                    url,
                    json=payload
                )


                response.raise_for_status()


                data = response.json()


            result = data.get(
                "response",
                ""
            )


            if not result:

                raise AIAnalysisProviderError(
                    "Ollama lieferte keine Antwort."
                )


            return str(result)



        except (
            httpx.TimeoutException,
            httpx.ConnectError
        ) as e:

            # Wird von tenacity erneut versucht
            raise e



        except httpx.HTTPStatusError as e:

            raise AIAnalysisProviderError(
                f"Ollama HTTP Fehler: {e.response.status_code}"
            ) from e



        except httpx.RequestError as e:

            raise AIAnalysisProviderError(
                f"Ollama Kommunikationsfehler: {e}"
            ) from e



        except Exception as e:

            raise AIAnalysisProviderError(
                f"Unerwarteter Fehler im OllamaProvider: {e}"
            ) from e
