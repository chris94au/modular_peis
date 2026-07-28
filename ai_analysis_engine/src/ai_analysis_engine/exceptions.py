from peis_core.exceptions import ProviderError, PEISError

class AIAnalysisError(PEISError):
    """Basis-Exception für die AI Analysis Engine."""
    pass

class AIAnalysisProviderError(ProviderError):
    """Wird geworfen, wenn die LLM-Kommunikation oder das Parsing fehlschlägt (mappt auf peis_core ProviderError)."""
    pass

class DocumentTooLargeError(AIAnalysisError):
    """Wird geworfen, wenn die Dokumentengröße das Limit überschreitet."""
    pass
