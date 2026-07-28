from enum import Enum
from pydantic import Field
from peis_core.models.common import EntityModel, EntityID

class EvidenceType(str, Enum):
    """Zulässige Typen eines Beweises/Belegs."""
    SCIENTIFIC_PAPER = "SCIENTIFIC_PAPER"
    STATISTIC = "STATISTIC"
    PRIMARY_SOURCE = "PRIMARY_SOURCE"
    EXPERT_STATEMENT = "EXPERT_STATEMENT"

class EvidenceRelation(str, Enum):
    """Beziehung des Belegs zur Behauptung."""
    RELATED = "RELATED"  # Neu: Neutrale Dokumentreferenz ohne epistemische Wertung
    SUPPORTS = "SUPPORTS"
    CONTRADICTS = "CONTRADICTS"
    CONTEXTUALIZES = "CONTEXTUALIZES"

class Evidence(EntityModel):
    """Beschreibt einen Beleg, der eine Behauptung stützt, ihr widerspricht oder sie kontextualisiert."""
    claim_id: EntityID = Field(..., description="ID des zugehörigen Claims")
    evidence_type: EvidenceType = Field(..., description="Art des Beweises")
    relation: EvidenceRelation = Field(..., description="Beziehung zum Claim")
    reference: str = Field(..., min_length=1, description="Referenz oder Zitat")
    evidence_strength: float = Field(..., ge=0.0, le=1.0, description="Aussagekraft/Evidenzstärke (0.0 - 1.0)")
