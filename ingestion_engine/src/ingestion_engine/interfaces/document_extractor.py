from abc import ABC, abstractmethod


class DocumentExtractor(ABC):
    """
    Vertrag für alle Dokument-Extraktoren.

    Ein Extractor transformiert rohe Eingabedaten
    (HTML, PDF-Text, RSS-Inhalte etc.) in strukturierte
    Rohdaten für die weitere Verarbeitung.
    """

    @abstractmethod
    def extract(self, raw: str) -> dict:
        """
        Extrahiert strukturierte Informationen aus Rohdaten.

        Args:
            raw:
                Unverarbeiteter Dokumentinhalt.

        Returns:
            Dictionary mit extrahierten Dokumentdaten.

        Raises:
            NotImplementedError:
                Falls keine konkrete Implementierung existiert.
        """
        pass
