from abc import ABC, abstractmethod
from typing import TypeVar, Generic
from peis_core.models.common import EntityID

T = TypeVar('T')

class StorageProvider(ABC, Generic[T]):
    """Generischer Vertrag für die persistente Speicherung beliebiger Entitäten ohne Any-Typen."""
    
    @abstractmethod
    def save(self, entity: T) -> None:
        """Speichert die Entität persistent ab."""
        pass

    @abstractmethod
    def load(self, id: EntityID) -> T:
        """Lädt die Entität anhand ihrer ID."""
        pass
    
    @abstractmethod
    def delete(self, id: EntityID) -> None:
        """
        Löscht eine Entität anhand ihrer ID.

        Die konkrete Implementierung entscheidet,
        ob physisches Löschen oder Soft-Delete verwendet wird.
        """
        pass
