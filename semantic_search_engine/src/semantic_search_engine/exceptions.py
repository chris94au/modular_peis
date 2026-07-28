from peis_core.exceptions import ProviderError, PEISError

class EmbeddingError(ProviderError):
    """Wird geworfen, wenn die Generierung von Embeddings fehlschlägt."""
    pass

class VectorIndexError(ProviderError):
    """Wird geworfen, wenn FAISS-Index-Operationen fehlschlagen."""
    pass

__all__ = ["EmbeddingError", "VectorIndexError", "ProviderError", "PEISError"]
