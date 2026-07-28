
class PEISError(Exception):
    """Basis-Exception für alle PEIS-bezogenen Fehler."""
    pass

class ProviderError(PEISError):
    """Wird geworfen, wenn ein Provider-Interface eine Operation nicht ausführen kann."""
    pass

class ResourceNotFoundError(PEISError):
    """Wird geworfen, wenn eine angeforderte Entität (z.B. per ID) nicht gefunden wurde."""
    pass
