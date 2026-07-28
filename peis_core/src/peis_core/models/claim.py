from enum import Enum
from pydantic import Field
from peis_core.models.common import EntityModel, EntityID


class ClaimType(str, Enum):
    """Zulässige Typen einer Behauptung."""
    FACTUAL = "FACTUAL"
    STATISTICAL = "STATISTICAL"
    CAUSAL = "CAUSAL"
    PREDICTION = "PREDICTION"
    OPINION = "OPINION"


class ClaimStatus(str, Enum):
    """
    Beschreibt den aktuellen Evidenzzustand eines Claims.

    Dieser Status bewertet nicht die objektive Wahrheit einer Aussage,
    sondern ausschließlich die derzeit vorliegende Evidenzlage im System.
    """
    UNVERIFIED = "UNVERIFIED"
    EVIDENCE_SUPPORTS = "EVIDENCE_SUPPORTS"
    EVIDENCE_CONTRADICTS = "EVIDENCE_CONTRADICTS"
    EVIDENCE_CONFLICT = "EVIDENCE_CONFLICT"


class Claim(EntityModel):
    """Repräsentiert eine extrahierte oder formulierte Aussage."""
    
    statement: str = Field(
        ...,
        min_length=1,
        description="Aussage der Behauptung"
    )

    claim_type: ClaimType = Field(
        ...,
        description="Klassifizierung der Behauptung"
    )

    status: ClaimStatus = Field(
        ...,
        description=(
            "Aktueller Evidenzstatus des Claims. "
            "Beschreibt die Beziehung zwischen vorhandener Evidenz "
            "und der Behauptung, nicht deren absolute Wahrheit."
        )
    )

    document_id: EntityID | None = Field(
        None,
        description="Optionaler Verweis auf das Ursprungsdokument"
    )

    extraction_confidence: float = Field(
        ...,
        ge=0.0,
        le=1.0,
        description=(
            "Konfidenz der automatischen Extraktion. "
            "Bewertet ausschließlich die Sicherheit der Erkennung "
            "und NICHT die Wahrheit der Behauptung."
        )
    )
