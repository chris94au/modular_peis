from pydantic import BaseModel, ConfigDict, Field
from peis_core.models.claim import Claim
from peis_core.models.evidence import Evidence
from evidence_linking_engine.dto.evidence_edge import EvidenceEdge

class EvidenceGraph(BaseModel):
    """Transientes Analyseergebnis der Evidenzverknüpfung."""
    model_config = ConfigDict(extra="forbid", frozen=True)

    claims: list[Claim] = Field(default_factory=list, description="Liste der analysierten Claims")
    evidence: list[Evidence] = Field(default_factory=list, description="Liste der generierten Evidenzen")
    edges: list[EvidenceEdge] = Field(default_factory=list, description="Liste der Graph-Kanten")
