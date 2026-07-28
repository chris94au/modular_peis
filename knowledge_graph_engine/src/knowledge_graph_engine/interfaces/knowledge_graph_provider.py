from abc import ABC, abstractmethod
from typing import Any
from uuid import UUID
from peis_core.models.common import EntityModel
from knowledge_graph_engine.dto.query_dto import GraphQueryRequest, GraphQueryResult
from typing import Mapping

class KnowledgeGraphProvider(ABC):
    """Schnittstellenvertrag für die Bereitstellung von Graphenoperationen in PEIS."""

    @abstractmethod
    def add_node(self, entity: EntityModel) -> None:
        """Fügt eine unterstützte PEIS-Entität als Knoten hinzu."""
        pass

    @abstractmethod
    def add_relation(
        self, 
        source_id: UUID, 
        target_id: UUID, 
        relation_type: str, 
        attributes: Mapping[str, Any] | None = None
    ) -> None:
        """Fügt eine gerichtete Kante mit einem generischen Relationstyp hinzu."""
        pass

    @abstractmethod
    def query_graph(self, request: GraphQueryRequest) -> GraphQueryResult:
        """Führt eine strukturierte Abfrage auf dem Wissensgraphen aus."""
        pass
