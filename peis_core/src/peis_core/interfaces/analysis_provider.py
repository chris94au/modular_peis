from abc import ABC, abstractmethod
from peis_core.models.document import Document
from peis_core.models.claim import Claim

class AnalysisProvider(ABC):
    """Vertrag für die Analyse von Informationsinhalten."""
    
    @abstractmethod
    def analyze(self, document: Document) -> list[Claim]:
        """Extrahiert Behauptungen (Claims) aus einem Dokument."""
        pass
