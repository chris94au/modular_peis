from typing import Any, Mapping
from uuid import UUID
import networkx as nx

from peis_core.models.common import EntityModel
from peis_core.models.source import Source
from peis_core.models.document import Document
from peis_core.models.claim import Claim
from peis_core.models.evidence import Evidence

from knowledge_graph_engine.dto.query_dto import (
    GraphQueryRequest,
    GraphQueryResult,
    GraphNodeDTO,
    GraphEdgeDTO,
)

from knowledge_graph_engine.interfaces.knowledge_graph_provider import KnowledgeGraphProvider
from knowledge_graph_engine.dto.query_dto import GraphQueryRequest, GraphQueryResult
from knowledge_graph_engine.exceptions import NodeNotFoundError, InvalidGraphOperationError

class NetworkXKnowledgeGraphEngine(KnowledgeGraphProvider):
    """
    NetworkX-basierte Implementierung der Knowledge Graph Engine.
    
    Architekturprinzip: Epistemisch neutral. Die Engine speichert ausschließlich 
    explizit übergebene Entitäten und generische Beziehungen, ohne Interpretationen 
    oder automatische semantische Ableitungen vorzunehmen.
    """

    def __init__(self) -> None:
        self.graph: nx.DiGraph = nx.DiGraph()

    def add_node(self, entity: EntityModel) -> None:
        if not isinstance(entity, (Source, Document, Claim, Evidence)):
            raise InvalidGraphOperationError(
                f"Entität vom Typ {type(entity)} wird vom Knowledge Graph nicht unterstützt. "
                "Erlaubt sind ausschließlich Source, Document, Claim und Evidence."
            )
        
        node_id = str(entity.id)
        entity_type = entity.__class__.__name__
        attributes = entity.model_dump(mode="json")
        attributes["node_type"] = entity_type
        
        # Hinzufügen ohne Modifikation der Original-Entity
        self.graph.add_node(node_id, **attributes)

    def add_relation(
        self, 
        source_id: UUID, 
        target_id: UUID, 
        relation_type: str, 
        attributes: Mapping[str, Any] | None = None
    ) -> None:
        s_id_str = str(source_id)
        t_id_str = str(target_id)

        if not self.graph.has_node(s_id_str):
            raise NodeNotFoundError(f"Quellknoten {s_id_str} existiert nicht im Graphen.")
        if not self.graph.has_node(t_id_str):
            raise NodeNotFoundError(f"Zielknoten {t_id_str} existiert nicht im Graphen.")

        if not relation_type or not isinstance(relation_type, str) or not relation_type.strip():
            raise InvalidGraphOperationError("Der Relationstyp muss ein gültiger, nicht-leerer String sein.")
        
        cleaned_relation_type = relation_type.strip()
        if len(cleaned_relation_type) > 100:
            raise InvalidGraphOperationError("Der Relationstyp überschreitet die maximale Länge von 100 Zeichen.")

        edge_attrs = dict(attributes or {})
        edge_attrs["relation_type"] = cleaned_relation_type
        
        # Neutrale Speicherung der Kante ohne epistemische Interpretation
        self.graph.add_edge(s_id_str, t_id_str, **edge_attrs)

    def query_graph(self, request: GraphQueryRequest) -> GraphQueryResult:
        nodes_result: list[GraphNodeDTO] = []
        edges_result: list[GraphEdgeDTO] = []

        if request.node_id:
            n_id_str = str(request.node_id)
            if not self.graph.has_node(n_id_str):
                raise NodeNotFoundError(f"Knoten {n_id_str} nicht im Graphen gefunden.")
            
            subgraph = nx.ego_graph(self.graph, n_id_str, radius=request.depth, undirected=False)
            
            for node, data in subgraph.nodes(data=True):
                nodes_result.append(GraphNodeDTO(id=node, **data))
            
            for u, v, data in subgraph.edges(data=True):
                if request.relation_type and data.get("relation_type") != request.relation_type:
                    continue
                edges_result.append({"source": u, "target": v, **data})
        else:
            for node, data in self.graph.nodes(data=True):
                nodes_result.append(GraphNodeDTO(id=node, **data))
            
            for u, v, data in self.graph.edges(data=True):
                if request.relation_type and data.get("relation_type") != request.relation_type:
                    continue
                edges_result.append(GraphEdgeDTO(source=u, target=v, **data))

        return GraphQueryResult(nodes=nodes_result, edges=edges_result)
