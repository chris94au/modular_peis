from abc import ABC, abstractmethod

from peis_core.models.document import Document

from ai_analysis_engine.dto.analysis_result import AnalysisResult


class FullAnalysisProvider(ABC):
    """
    Erweiterter Analysevertrag für vollständige PEIS Analysen.

    Liefert neben Claims zusätzliche semantische Informationen.
    """

    @abstractmethod
    def analyze_full(
        self,
        document: Document
    ) -> AnalysisResult:
        """
        Führt eine vollständige Dokumentanalyse durch.

        Ergebnis:
        - Zusammenfassung
        - Claims
        - Argumentstrukturen
        """

        pass
