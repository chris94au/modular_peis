from typing import Any
import requests
from bs4 import BeautifulSoup

from peis_core.interfaces.search_provider import SearchProvider
from peis_core.models.search import SearchRequest, SearchResult
from peis_core.exceptions import ProviderError
from research_engine.utils.document_identity import create_document_id


class DuckDuckGoProvider(SearchProvider):
    """
    DuckDuckGo HTML Search Provider.
    Kein API-Key notwendig.
    """

    URL = "https://html.duckduckgo.com/html/"

    def __init__(self, timeout: int = 10):
        self.timeout = timeout

    def search(self, request: SearchRequest) -> list[SearchResult]:
        try:
            response = requests.post(
                self.URL,
                data={"q": request.query},
                headers={
                    "User-Agent": "Mozilla/5.0"
                },
                timeout=self.timeout
            )

            response.raise_for_status()

            soup = BeautifulSoup(response.text, "html.parser")

            results = []

            for index, item in enumerate(
                soup.select(".result")[:request.limit]
            ):
                title = item.select_one(".result__title")
                link = item.select_one(".result__a")
                snippet = item.select_one(".result__snippet")

                if not link:
                    continue

                results.append(
                    SearchResult(
                        document_id=create_document_id(link.get("href", "")),
                        score=1.0 / (index + 1),
                        explanation="DuckDuckGo relevance ranking",
                        metadata={
                            "provider": "duckduckgo",
                            "title": title.get_text(strip=True)
                            if title else None,
                            "url": link.get("href"),
                            "snippet": snippet.get_text(strip=True)
                            if snippet else None,
                        }
                    )
                )

            return results
        except requests.RequestException as e:
            raise ProviderError(f"DuckDuckGo search failed: {e}") from e
        except Exception as e:
            raise ProviderError(f"Unexpected error in DuckDuckGoProvider: {e}") from e
