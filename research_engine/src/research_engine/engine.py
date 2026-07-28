import hashlib
import logging
from typing import List, Optional
from peis_core.interfaces.search_provider import SearchProvider
from peis_core.models.search import SearchRequest, SearchResult
from peis_core.exceptions import ProviderError
from research_engine.utils.url import normalize_url

logger = logging.getLogger(__name__)

class ResearchEngine(SearchProvider):
    """
    ResearchEngine acts as a Composite SearchProvider aggregating multiple search providers.
    """
    def __init__(self, providers: Optional[List[SearchProvider]] = None):
        self._providers: List[SearchProvider] = providers or []

    def add_provider(self, provider: SearchProvider) -> None:
        self._providers.append(provider)

    @staticmethod
    def _normalize_snippet_hash(snippet: Optional[str]) -> str:
        if not snippet:
            return ""
        norm_snippet = " ".join(snippet.strip().lower().split())
        return hashlib.sha256(norm_snippet.encode("utf-8")).hexdigest()

    def search(self, request: SearchRequest) -> list[SearchResult]:
        collected_results: List[SearchResult] = []
        seen_keys = set()

        for provider in self._providers:
            try:
                results = provider.search(request)
                for res in results:
                    url = res.metadata.get("url")
                    norm_url = normalize_url(url) if url else ""
                    title = res.metadata.get("title") or ""
                    norm_title = title.strip().lower()
                    snippet = res.metadata.get("snippet") or ""
                    
                    if norm_url:
                        dedup_key = (norm_url, norm_title)
                    else:
                        snippet_hash = self._normalize_snippet_hash(snippet)
                        dedup_key = (norm_title, snippet_hash)
                    
                    if dedup_key not in seen_keys:
                        seen_keys.add(dedup_key)
                        collected_results.append(res)
            except (ProviderError, Exception) as e:
                logger.warning(
                    f"Provider {provider.__class__.__name__} failed during search execution, continuing aggregation: {e}",
                    exc_info=True
                )
                continue

        return collected_results[:request.limit]

    def research(self, request: SearchRequest) -> list[SearchResult]:
        return self.search(request)
