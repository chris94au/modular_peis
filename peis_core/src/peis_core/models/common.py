from datetime import datetime
from uuid import UUID
from pydantic import BaseModel, ConfigDict, Field

EntityID = UUID

class EntityModel(BaseModel):
    """Basismodell für alle langlebigen PEIS-Entitäten. 
    Verbietet strikt unbekannte Felder (extra='forbid')."""
    model_config = ConfigDict(extra="forbid", frozen=False)

    id: EntityID = Field(..., description="Eindeutige UUID der Entität")
    created_at: datetime = Field(..., description="Zeitpunkt der Erstellung")
    updated_at: datetime = Field(..., description="Zeitpunkt der letzten Aktualisierung")
