import pytest
from pydantic import ValidationError
from peis_core.interfaces import (
    DocumentProvider,
    SearchProvider,
    AnalysisProvider,
    StorageProvider,
    EvaluationProvider
)

from peis_core.models import Document, SearchResult


def test_interfaces_cannot_be_instantiated():
    """
    Stellt sicher, dass abstrakte Schnittstellen
    nicht direkt instanziiert werden können.
    """

    with pytest.raises(TypeError):
        DocumentProvider()

    with pytest.raises(TypeError):
        SearchProvider()

    with pytest.raises(TypeError):
        AnalysisProvider()

    with pytest.raises(TypeError):
        StorageProvider[Document]()

    with pytest.raises(TypeError):
        EvaluationProvider()

def test_search_result_requires_document_reference():
    with pytest.raises(ValidationError):
        SearchResult(
            score=0.9
        )
