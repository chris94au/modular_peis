import httpx

from tenacity import (
    retry,
    retry_if_exception_type,
    stop_after_attempt,
    wait_exponential
)

from ai_analysis_engine.interfaces.llm_provider import LLMProvider
from ai_analysis_engine.exceptions import AIAnalysisProviderError


class OpenAICompatibleProvider(LLMProvider):
    """
    Infrastruktur-Adapter für OpenAI-kompatible APIs.

    Unterstützt:
    - OpenAI
    - vLLM
    - LM Studio
    - LocalAI
    """


    def __init__(
        self,
        endpoint_url: str = "http://localhost:8000/v1/chat/completions",
        api_key: str = "not-needed",
        model: str = "gpt-3.5-turbo",
        timeout: float = 30.0
    ):

        self.endpoint_url = endpoint_url
        self.api_key = api_key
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


        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }



        messages = []


        if system_prompt:

            messages.append(
                {
                    "role": "system",
                    "content": system_prompt
                }
            )


        messages.append(
            {
                "role": "user",
                "content": prompt
            }
        )



        payload = {
            "model": self.model,
            "messages": messages,
            "temperature": 0.1,
            "response_format": {
                "type": "json_object"
            }
        }



        try:

            with httpx.Client(
                timeout=self.timeout
            ) as client:

                response = client.post(
                    self.endpoint_url,
                    json=payload,
                    headers=headers
                )


                if response.status_code >= 500:
                    response.raise_for_status()


                response.raise_for_status()


                data = response.json()



            choices = data.get(
                "choices",
                []
            )


            if not choices:

                raise AIAnalysisProviderError(
                    "OpenAI-kompatible API lieferte keine Choices zurück."
                )


            content = (
                choices[0]
                .get("message", {})
                .get("content", "")
            )


            if not content:

                raise AIAnalysisProviderError(
                    "OpenAI-kompatible API lieferte leere Antwort."
                )


            return str(content)



        except (
            httpx.TimeoutException,
            httpx.ConnectError
        ) as e:

            # Retry durch tenacity
            raise e



        except httpx.HTTPStatusError as e:

            raise AIAnalysisProviderError(
                f"OpenAI-kompatibler HTTP Fehler: {e.response.status_code}"
            ) from e



        except httpx.RequestError as e:

            raise AIAnalysisProviderError(
                f"Kommunikationsfehler mit OpenAI-kompatiblem Endpunkt: {e}"
            ) from e



        except Exception as e:

            raise AIAnalysisProviderError(
                f"Unerwarteter Fehler im OpenAICompatibleProvider: {e}"
            ) from e
