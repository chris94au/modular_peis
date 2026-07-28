from uuid import UUID
from pydantic import BaseModel, ConfigDict, Field

class EvidenceEdge(BaseModel):
    """Typsicherer Graphen-Link zwischen Claim, Evidence und Document."""
    model_config = ConfigDict(extra="forbid", frozen=True)

    claim_id: UUID = Field(..., description="ID des verknüpften Claims")
    evidence_id: UUID = Field(..., description="ID des erzeugten Evidence-Objekts")
    document_id: UUID = Field(..., description="ID des verknüpften Dokuments")
