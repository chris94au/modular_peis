from pydantic import Field
from peis_core.models.common import EntityModel, EntityID

class ResearchReport(EntityModel):
    """Konsolidierter Forschungsbericht zu einer spezifischen Fragestellung (entkoppelt durch Referenzen)."""
    question: str = Field(..., min_length=1, description="Die ursprüngliche Fragestellung")
    summary: str = Field(..., min_length=1, description="Synthetisierte Zusammenfassung der Erkenntnisse")
    claim_ids: list[EntityID] = Field(default_factory=list, description="Liste referenzierter Claim-IDs")
    evidence_ids: list[EntityID] = Field(default_factory=list, description="Liste referenzierter Evidence-IDs")
    source_ids: list[EntityID] = Field(default_factory=list, description="Liste referenzierter Source-IDs")
    uncertainties: list[str] = Field(default_factory=list, description="Aufgedeckte Unklarheiten oder Wissenslücken")
