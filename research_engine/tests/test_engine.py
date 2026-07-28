from peis_core.models.search import SearchRequest
from research_engine.engine import ResearchEngine
from research_engine.providers.mock_provider import MockSearchProvider
from research_engine.utils.url import normalize_url
from research_engine.utils.document_identity import create_document_id

def test_url_normalization():
    assert normalize_url("https://EXAMPLE.com/test/#abc") == "https://example.com/test"

def test_document_id_determinism():
    url = "https://example.com/article"
    id1 = create_document_id(url)
    id2 = create_document_id(url)
    assert id1 == id2

def test_three_provider_deduplication():
    p1 = MockSearchProvider([{"title": "Test Article", "url": "https://example.com/a", "snippet": "Snippet"}])
    p2 = MockSearchProvider([{"title": "Test Article", "url": "https://EXAMPLE.COM/a/", "snippet": "Snippet"}])
    p3 = MockSearchProvider([{"title": "Test Article", "url": "https://example.com/a#section", "snippet": "Snippet"}])
    
    engine = ResearchEngine(providers=[p1, p2, p3])
    results = engine.search(SearchRequest(query="Test", limit=10))
    
    assert len(results) == 1
