from enum import Enum
from typing import Any
from pydantic import Field
from peis_core.models.common import EntityModel, EntityID


class EvidenceType(str, Enum):
    """Klassifizierung der Evidenzart."""
    DOCUMENT_SNIPPET = "DOCUMENT_SNIPPET"
    QUOTATION = "QUOTATION"
    STATISTICAL_DATA = "STATISTICAL_DATA"
    OTHER = "OTHER"


class EvidenceRelation(str, Enum):
    """Epistemische Auswirkung der Evidenz auf eine Aussage."""
    SUPPORTS = "SUPPORTS"
    CONTRADICTS = "CONTRADICTS"
    RELATED = "RELATED"


class Evidence(EntityModel):
    """
    Kanonisches Evidenz-Modell im PEIS-System.
    
    Verknüpft Aussagen (Claims) mit Belegen aus Dokumenten oder Quellen.
    """

    claim_id: EntityID | None = Field(
        None,
        description="Referenz auf die ID des dazugehörigen Claims"
    )

    source_id: EntityID | None = Field(
        None,
        description="Referenz auf die ID der ursprünglichen Quelle"
    )

    document_id: EntityID | None = Field(
        None,
        description="Referenz auf das konkrete Dokument"
    )

    text: str = Field(
        ...,
        min_length=1,
        description="Evidenztext oder Zitat aus dem Dokument"
    )

    evidence_type: EvidenceType = Field(
        default=EvidenceType.DOCUMENT_SNIPPET,
        description="Typisierung des Belegs"
    )

    relation: EvidenceRelation = Field(
        default=EvidenceRelation.RELATED,
        description="Epistemische Auswirkung (unterstützt, widerspricht, bezogen)"
    )

    evidence_strength: float = Field(
        default=1.0,
        ge=0.0,
        le=1.0,
        description="Stärke/Gewichtung des Belegs (0.0 bis 1.0)"
    )

    metadata: dict[str, Any] = Field(
        default_factory=dict,
        description="Zusätzliche Metadaten"
    )