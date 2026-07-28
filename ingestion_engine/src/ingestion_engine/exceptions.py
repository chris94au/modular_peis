class IngestionError(Exception):
    """Basis-Exception für Fehler in der Ingestion Engine."""
    pass

class ExtractionError(IngestionError):
    """Wird ausgelöst, wenn das Extrahieren von Inhalten fehlschlägt."""
    pass

class LanguageDetectionError(IngestionError):
    """Wird ausgelöst, wenn die Spracherkennung fehlschlägt."""
    pass
