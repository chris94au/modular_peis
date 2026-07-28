from abc import ABC, abstractmethod
from peis_core.models.search import SearchRequest, SearchResult

class SearchProvider(ABC):
    """Vertrag für Suchsysteme."""
    
    @abstractmethod
    def search(self, request: SearchRequest) -> list[SearchResult]:
        """Führt eine Suche basierend auf der Request aus."""
        pass
