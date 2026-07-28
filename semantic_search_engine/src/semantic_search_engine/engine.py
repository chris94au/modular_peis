import numpy as np
import faiss

from peis_core.interfaces import SearchProvider
from peis_core.models import SearchRequest, SearchResult, Document
from peis_core.models.common import EntityID
from semantic_search_engine.embeddings import EmbeddingService
from semantic_search_engine.exceptions import VectorIndexError


class SemanticSearchEngine(SearchProvider):
    """
    Eigenständige semantische Suchmaschine für PEIS-Dokumente.
    Implementiert den peis_core SearchProvider-Vertrag über FAISS IndexFlatIP.
    """

    def __init__(self, embedding_service: EmbeddingService | None = None, model_name: str = "intfloat/multilingual-e5-base") -> None:
        self.embedding_service = embedding_service or EmbeddingService(model_name=model_name)
        self.dimension = self.embedding_service.dimension
        
        try:
            # IndexFlatIP mit normalisierten Vektoren entspricht mathematisch der Kosinus-Ähnlichkeit
            self.index: faiss.IndexFlatIP = faiss.IndexFlatIP(self.dimension)
        except Exception as e:
            raise VectorIndexError(f"Fehler beim Initialisieren des FAISS-Index: {e}") from e

        self.documents: list[Document] = []
        self.doc_id_to_idx: dict[EntityID, int] = {}

    def index_documents(self, documents: list[Document]) -> None:
        """
        Indiziert eine Liste von Dokumenten im FAISS-Vektorindex.
        Verhindert Duplikate anhand der Dokumenten-ID und hält Index & Dokumente synchron.
        """
        if not documents:
            return

        new_docs = [
            doc for doc in documents
            if doc.id not in self.doc_id_to_idx
        ]

        if not new_docs:
            return

        texts = [doc.content for doc in new_docs]

        embeddings = self.embedding_service.encode_documents(texts)

        start_idx = len(self.documents)

        try:
            self.index.add(embeddings)

            for offset, doc in enumerate(new_docs):
                idx = start_idx + offset
                self.documents.append(doc)
                self.doc_id_to_idx[doc.id] = idx

        except Exception as e:
            raise VectorIndexError(
                f"Fehler beim Synchronisieren des FAISS-Index: {e}"
            ) from e
        
    def search(self, request: SearchRequest) -> list[SearchResult]:
        """
        Führt eine semantische Ähnlichkeitssuche basierend auf der SearchRequest aus.
        Erfüllt den SearchProvider-Vertrag aus peis_core.
        """
        if self.index.ntotal == 0 or not self.documents:
            return []

        query_embedding = self.embedding_service.encode_query(request.query)

        k = min(request.limit, self.index.ntotal)
        if k <= 0:
            return []

        try:
            scores, indices = self.index.search(query_embedding, k)
        except Exception as e:
            raise VectorIndexError(f"Fehler bei der FAISS-Vektorsuche: {e}") from e

        results: list[SearchResult] = []
        for score, idx in zip(scores[0], indices[0]):
            if idx == -1 or idx >= len(self.documents):
                continue
            doc = self.documents[idx]
            results.append(
                SearchResult(
                    document_id=doc.id,
                    score=float(score),
                    explanation=f"Semantischer Treffer über Modell {self.embedding_service.model_name}",
                    metadata={
                        "title": doc.title,
                        "source_url": doc.source_url,
                        "language": doc.language,
                        "model": self.embedding_service.model_name
                    }
                )
            )

        return results

    def clear(self) -> None:
        """Setzt den Vektorindex und die Dokumentensynchronisation zurück."""
        try:
            self.index = faiss.IndexFlatIP(self.dimension)
        except Exception as e:
            raise VectorIndexError(f"Fehler beim Zurücksetzen des FAISS-Index: {e}") from e
        self.documents = []
        self.doc_id_to_idx = {}


# Alias zur Erfüllung des Interface-Namens
SemanticSearchProvider = SemanticSearchEngine
