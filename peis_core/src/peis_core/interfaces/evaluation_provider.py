from abc import ABC, abstractmethod
from peis_core.models.source import Source
from peis_core.models.evaluation import SourceEvaluation

class EvaluationProvider(ABC):
    """Vertrag für die Bewertung der Informationsqualität von Quellen."""
    
    @abstractmethod
    def evaluate(self, source: Source) -> SourceEvaluation:
        """Führt eine Qualitätsbewertung der übergebenen Quelle durch."""
        pass
