from typing import Optional
import httpx

from peis_core.interfaces.search_provider import SearchProvider
from peis_core.models.search import SearchRequest, SearchResult
from peis_core.exceptions import ProviderError, PEISError

from research_engine.parsers.html_parser import HTMLParserService
from research_engine.utils.document_identity import create_document_id


class HTMLSearchProvider(SearchProvider):

    def __init__(
        self,
        target_urls: list[str],
        client: Optional[httpx.Client] = None
    ):
        self.target_urls = target_urls
        self._client = client or httpx.Client(
            timeout=10.0,
            follow_redirects=True
        )


    def search(
        self,
        request: SearchRequest
    ) -> list[SearchResult]:

        results: list[SearchResult] = []

        for index, url in enumerate(self.target_urls):

            try:
                response = self._client.get(
                    url,
                    headers={
                        "User-Agent": "PEIS-ResearchEngine/0.1.0"
                    }
                )

                response.raise_for_status()

                snippet = HTMLParserService.parse_snippet(
                    response.text
                )

                metadata = HTMLParserService.extract_metadata(
                    response.text
                )

                title = metadata.get("title") or url

                if (
                    not request.query
                    or request.query.lower() in title.lower()
                    or request.query.lower() in snippet.lower()
                ):

                    results.append(
                        SearchResult(
                            document_id=create_document_id(
                                url,
                                fallback_content=title + snippet
                            ),
                            score=1.0 / (index + 1),
                            explanation="HTML target scraping relevance",
                            metadata={
                                "provider": "html",
                                "title": title,
                                "url": url,
                                "snippet": snippet,
                                "source_type": "html_page"
                            }
                        )
                    )

            except (httpx.HTTPError, PEISError) as e:
                raise ProviderError(
                    f"HTML provider failed for {url}: {e}"
                ) from e

            except Exception as e:
                raise ProviderError(
                    f"Unexpected HTML provider failure for {url}: {e}"
                ) from e

        return results[:request.limit]
