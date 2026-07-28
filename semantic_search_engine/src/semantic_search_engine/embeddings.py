import numpy as np
from sentence_transformers import SentenceTransformer
from semantic_search_engine.exceptions import EmbeddingError

class EmbeddingService:
    """
    Abstraktionsschicht für Embedding-Modelle (z.B. sentence-transformers).
    Entkoppelt die Such-Engine von konkreten Bibliotheken und ermöglicht
    einen einfachen Austausch gegen andere Embedding-Provider (z.B. OpenAI, lokale LLMs).
    """

    def __init__(self, model_name: str = "intfloat/multilingual-e5-base") -> None:
        self.model_name = model_name
        try:
            self.model = SentenceTransformer(model_name)
        except Exception as e:
            raise EmbeddingError(f"Fehler beim Laden des Embedding-Modells '{model_name}': {e}") from e
        
        self._dimension: int = self.model.get_sentence_embedding_dimension()

    @property
    def dimension(self) -> int:
        return self._dimension

    def encode_documents(self, texts: list[str]) -> np.ndarray:
        """
        Kodiert Dokumententtexte in normalisierte Embeddings.
        Verwendet für E5-Modelle das Präfix 'passage: ' für optimale Retrieval-Qualität.
        """
        if not texts:
            return np.empty((0, self.dimension), dtype=np.float32)
        
        formatted_texts = [f"passage: {t}" for t in texts]
        try:
            embeddings = self.model.encode(
                formatted_texts,
                convert_to_numpy=True,
                normalize_embeddings=True
            )
        except Exception as e:
            raise EmbeddingError(f"Fehler beim Generieren der Dokument-Embeddings: {e}") from e

        return embeddings.astype(np.float32)

    def encode_query(self, query: str) -> np.ndarray:
        """
        Kodiert eine Suchanfrage in ein normalisiertes Embedding.
        Verwendet für E5-Modelle das Präfix 'query: '.
        """
        formatted_query = f"query: {query}"
        try:
            embedding = self.model.encode(
                [formatted_query],
                convert_to_numpy=True,
                normalize_embeddings=True
            )
        except Exception as e:
            raise EmbeddingError(f"Fehler beim Generieren des Query-Embeddings: {e}") from e

        return embedding.astype(np.float32)
