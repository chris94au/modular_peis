from abc import ABC, abstractmethod
from peis_core.models.common import EntityID
from peis_core.models.document import Document

class DocumentProvider(ABC):
    """Vertrag für die Bereitstellung von Dokumenten."""
    
    @abstractmethod
    def get_document(self, id: EntityID) -> Document:
        """Ruft ein einzelnes Dokument anhand seiner ID ab."""
        pass

    @abstractmethod
    def list_documents(self) -> list[Document]:
        """Gibt eine Liste verfügbarer Dokumente zurück."""
        pass
