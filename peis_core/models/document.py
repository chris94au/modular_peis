from datetime import datetime
from typing import Any
from pydantic import Field
from peis_core.models.common import EntityModel, EntityID

class Document(EntityModel):
    """Repräsentiert ein verarbeitetes Informationsobjekt."""
    title: str = Field(..., min_length=1, description="Titel des Dokuments (darf nicht leer sein)")
    content: str = Field(..., min_length=1, description="Vollständiger Textinhalt (darf nicht leer sein)")
    source_id: EntityID | None = Field(None, description="Optionaler Verweis auf die Ursprungsquelle")
    source_url: str | None = Field(None, description="Ursprungs-URL, falls vorhanden")
    publication_date: datetime | None = Field(None, description="Veröffentlichungsdatum")
    language: str = Field(..., description="Sprachcode (z.B. 'de', 'en')")
    metadata: dict[str, Any] = Field(default_factory=dict, description="Zusätzliche Metadaten")