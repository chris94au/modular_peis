from datetime import datetime, timezone
from uuid import uuid4
import pytest
from unittest.mock import MagicMock

from semantic_search_engine.embeddings import EmbeddingService
from semantic_search_engine.engine import SemanticSearchEngine

from peis_core.models import Document, SearchRequest
from peis_core.exceptions import ProviderError
from semantic_search_engine.exceptions import EmbeddingError


@pytest.fixture
def sample_documents() -> list[Document]:
    now = datetime.now(timezone.utc)
    return [
        Document(
            id=uuid4(),
            created_at=now,
            updated_at=now,
            title="Künstliche Intelligenz in der Medizin",
            content="Machine Learning Algorithmen unterstützen Ärzte bei der Krebsfrüherkennung und Diagnose.",
            language="de"
        ),
        Document(
            id=uuid4(),
            created_at=now,
            updated_at=now,
            title="Wirtschaft und Inflation",
            content="Die Verbraucherpreise steigen weltweit aufgrund von Lieferkettenproblemen und Energiekosten.",
            language="de"
        )
    ]


def test_engine_initialization():
    engine = SemanticSearchEngine()
    assert engine.dimension > 0
    assert engine.index.ntotal == 0


def test_index_and_search(sample_documents):
    engine = SemanticSearchEngine()
    engine.index_documents(sample_documents)

    assert engine.index.ntotal == 2

    request = SearchRequest(query="Medizinische Diagnose durch Algorithmen", limit=2)
    results = engine.search(request)

    assert len(results) > 0
    assert results[0].document_id == sample_documents[0].id
    assert results[0].score > 0.0
    assert results[0].metadata["title"] == sample_documents[0].title


def test_duplicate_indexing_prevention(sample_documents):
    engine = SemanticSearchEngine()
    engine.index_documents(sample_documents)
    engine.index_documents(sample_documents)  # Mehrfaches Hinzufügen

    assert engine.index.ntotal == 2
    assert len(engine.documents) == 2


def test_search_empty_index():
    engine = SemanticSearchEngine()
    request = SearchRequest(query="Test", limit=5)
    results = engine.search(request)
    assert results == []


def test_clear_index(sample_documents):
    engine = SemanticSearchEngine()
    engine.index_documents(sample_documents)
    assert engine.index.ntotal == 2

    engine.clear()
    assert engine.index.ntotal == 0
    assert engine.documents == []
    assert engine.doc_id_to_idx == {}

    results = engine.search(SearchRequest(query="Test", limit=5))
    assert results == []


def test_embedding_error_handling():
    mock_service = MagicMock(spec=EmbeddingService)
    mock_service.dimension = 384
    mock_service.model_name = "mock-model"
    mock_service.encode_query.side_effect = EmbeddingError("Encoding fehlgeschlagen")

    engine = SemanticSearchEngine(embedding_service=mock_service)

    with pytest.raises(ProviderError):
        engine.search(SearchRequest(query="Test", limit=5))
