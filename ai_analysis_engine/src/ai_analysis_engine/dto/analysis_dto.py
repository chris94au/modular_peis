from pydantic import BaseModel, ConfigDict, Field
from peis_core.models.claim import ClaimType

class ClaimDTO(BaseModel):
    """Internes DTO für extrahierte Behauptungen aus dem LLM-JSON."""
    model_config = ConfigDict(extra="forbid")
    
    statement: str = Field(..., min_length=1, description="Aussage der Behauptung")
    claim_type: ClaimType = Field(default=ClaimType.FACTUAL, description="Klassifizierung der Behauptung")
    extraction_confidence: float = Field(..., ge=0.0, le=1.0, description="Konfidenzwert zwischen 0 und 1")

class ArgumentDTO(BaseModel):
    """Internes DTO für extrahierte Argumente aus dem LLM-JSON."""
    model_config = ConfigDict(extra="forbid")
    
    premise: str = Field(..., min_length=1, description="Prämisse")
    conclusion: str = Field(..., min_length=1, description="Schlussfolgerung")
    confidence: float = Field(..., ge=0.0, le=1.0, description="Konfidenzwert zwischen 0 und 1")

class AnalysisDTO(BaseModel):
    """Internes Validierungs-DTO für die gesamte LLM-JSON-Struktur."""
    model_config = ConfigDict(extra="forbid")
    
    summary: str = Field(..., min_length=1, description="Zusammenfassung des Textes")
    claims: list[ClaimDTO] = Field(default_factory=list, description="Liste extrahierter Claims")
    arguments: list[ArgumentDTO] = Field(default_factory=list, description="Liste extrahierter Argumente")
