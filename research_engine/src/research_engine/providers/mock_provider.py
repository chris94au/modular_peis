from typing import List, Optional, Dict, Any
from datetime import datetime
from peis_core.interfaces.search_provider import SearchProvider
from peis_core.models.search import SearchRequest, SearchResult
from peis_core.exceptions import ProviderError
from research_engine.utils.document_identity import create_document_id

class MockSearchProvider(SearchProvider):
    def __init__(self, mock_data: Optional[List[Dict[str, Any]]] = None):
        self.mock_data = mock_data or [
            {
                "title": "Introduction to Epistemic Systems",
                "url": "https://example.com/epistemic-systems",
                "snippet": "An overview of personal epistemic information systems and knowledge validation.",
                "publication_date": datetime(2026, 1, 15, 10, 0, 0),
                "source_type": "web"
            },
            {
                "title": "Advanced Web Research Methodologies",
                "url": "https://example.com/web-research",
                "snippet": "Techniques for gathering reliable sources and parsing structured web data effectively.",
                "publication_date": datetime(2026, 2, 10, 14, 30, 0),
                "source_type": "article"
            }
        ]

    def search(self, request: SearchRequest) -> list[SearchResult]:
        try:
            query = request.query
            filtered = []
            for index, item in enumerate(self.mock_data):
                title = item.get("title", "")
                snippet = item.get("snippet", "")
                url = item.get("url", "")
                if not query or query.lower() in title.lower() or query.lower() in snippet.lower():
                    pub_date = item.get("publication_date")
                    pub_date_str = pub_date.isoformat() if isinstance(pub_date, datetime) else pub_date
                    filtered.append(
                        SearchResult(
                            document_id=create_document_id(url),
                            score=1.0 / (index + 1),
                            explanation="Mock provider relevance",
                            metadata={
                                "provider": "mock",
                                "title": title,
                                "url": url,
                                "snippet": snippet,
                                "publication_date": pub_date_str,
                                "source_type": item.get("source_type", "web")
                            }
                        )
                    )
            return filtered[:request.limit]
        except Exception as e:
            raise ProviderError(f"MockSearchProvider failed: {e}") from e
