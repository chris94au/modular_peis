from typing import Optional
import requests

from peis_core.interfaces.search_provider import SearchProvider
from peis_core.models.search import SearchRequest, SearchResult
from peis_core.exceptions import ProviderError, PEISError

from research_engine.parsers.rss_parser import RSSParser
from research_engine.utils.document_identity import create_document_id


class RSSSearchProvider(SearchProvider):

    def __init__(
        self,
        feeds: Optional[list[str]] = None,
        timeout: int = 10
    ):
        self.feeds = feeds or []
        self.timeout = timeout


    def search(
        self,
        request: SearchRequest
    ) -> list[SearchResult]:

        results: list[SearchResult] = []

        for feed_url in self.feeds:

            try:

                response = requests.get(
                    feed_url,
                    headers={
                        "User-Agent": "PEIS Research Engine"
                    },
                    timeout=self.timeout
                )

                response.raise_for_status()

                sources = RSSParser.parse(
                    response.text,
                    source_type="rss"
                )


                for index, source in enumerate(sources):

                    title = source.get("title", "")
                    snippet = source.get("snippet", "")

                    searchable = (
                        title.lower()
                        + " "
                        + snippet.lower()
                    )

                    if (
                        request.query.strip()
                        and request.query.lower()
                        not in searchable
                    ):
                        continue


                    url = source.get("url", "")

                    publication_date = source.get(
                        "publication_date"
                    )

                    results.append(
                        SearchResult(
                            document_id=create_document_id(
                                url,
                                fallback_content=title + snippet
                            ),
                            score=1 / (index + 1),
                            explanation=(
                                "RSS feed relevance "
                                "based on chronological ranking"
                            ),
                            metadata={
                                "provider": "rss",
                                "title": title,
                                "url": url,
                                "snippet": snippet,
                                "publication_date": (
                                    publication_date.isoformat()
                                    if hasattr(
                                        publication_date,
                                        "isoformat"
                                    )
                                    else publication_date
                                ),
                                "source_type": source.get(
                                    "source_type"
                                ),
                                "feed": feed_url
                            }
                        )
                    )

            except (requests.RequestException, PEISError) as e:
                raise ProviderError(
                    f"RSS provider failed for {feed_url}: {e}"
                ) from e

            except Exception as e:
                raise ProviderError(
                    f"Unexpected RSS provider failure for {feed_url}: {e}"
                ) from e


        return results[:request.limit]
