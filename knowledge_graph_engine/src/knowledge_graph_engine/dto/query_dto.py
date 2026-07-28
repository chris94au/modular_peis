from typing import Any
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class GraphNodeDTO(BaseModel):
    """
    Serialisierte Darstellung eines Graphknotens.
    Enthält ausschließlich gespeicherte Attribute ohne semantische Interpretation.
    """
    model_config = ConfigDict(extra="allow", frozen=True)

    id: str = Field(description="Eindeutige ID des Graphknotens")


class GraphEdgeDTO(BaseModel):
    """
    Serialisierte Darstellung einer gerichteten Graphkante.
    """
    model_config = ConfigDict(extra="allow", frozen=True)

    source: str = Field(description="Quellknoten der gerichteten Kante")
    target: str = Field(description="Zielknoten der gerichteten Kante")


class GraphQueryRequest(BaseModel):
    """Definiert die Parameter für eine Graphenabfrage."""
    
    model_config = ConfigDict(extra="forbid", frozen=True)

    node_id: UUID | None = Field(
        None,
        description="Optionaler Startknoten zur Abfrage des lokalen Umfelds"
    )

    relation_type: str | None = Field(
        None,
        description="Optionaler Filter nach generischem Beziehungstyp"
    )

    depth: int = Field(
        1,
        ge=1,
        description="Suchtiefe für Nachbarschaftsabfragen"
    )


class GraphQueryResult(BaseModel):
    """
    Liefert die Ergebnisse einer Graphabfrage.
    """
    
    model_config = ConfigDict(extra="forbid", frozen=True)

    nodes: list[GraphNodeDTO] = Field(
        default_factory=list,
        description="Liste gefundener Graphknoten"
    )

    edges: list[GraphEdgeDTO] = Field(
        default_factory=list,
        description="Liste gefundener Graphkanten"
    )
