from pydantic import BaseModel, ConfigDict, Field
from peis_core.models.claim import Claim
from peis_core.models.evidence import Evidence
from peis_core.models.source import Source

class ResearchData(BaseModel):
    """
    Input DTO für die Report Generation Engine.
    Enthält die gesammelten Analyse- und Rechercheobjekte vor der Konsolidierung.
    Strikte Ablehnung unbekannter Felder (extra='forbid').
    """
    model_config = ConfigDict(
        extra="forbid",
        frozen=True
    )

    question: str = Field(..., min_length=1, description="Die ursprüngliche Fragestellung")
    summary: str = Field(..., min_length=1, description="Synthetisierte Zusammenfassung der Erkenntnisse")
    claims: list[Claim] = Field(default_factory=list, description="Liste analysierter Claims")
    evidence: list[Evidence] = Field(default_factory=list, description="Liste zugehöriger Evidenzbelege")
    sources: list[Source] = Field(default_factory=list, description="Liste referenzierter Quellen")
    uncertainties: list[str] = Field(default_factory=list, description="Identifizierte Wissenslücken oder Unklarheiten")
