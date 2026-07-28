from typing import Any
from pydantic import BaseModel, ConfigDict, Field
from peis_core.models.common import EntityID

class SearchRequest(BaseModel):
    """Definiert eine Suchanfrage an ein Suchsystem."""
    model_config = ConfigDict(extra="forbid")

    query: str = Field(..., min_length=1, description="Der Suchbegriff oder die Suchphrase")
    limit: int = Field(..., gt=0, description="Maximale Anzahl der zurückzugebenden Ergebnisse")
    filters: dict[str, Any] = Field(default_factory=dict, description="Optionale Suchfilter")

class SearchResult(BaseModel):
    """Repräsentiert ein einzelnes Ergebnis einer Suche."""
    model_config = ConfigDict(extra="forbid")

    document_id: EntityID | None = Field(None, description="Referenz auf das verarbeitete Dokument, falls vorhanden")
    score: float = Field(..., description="Relevanz-Score des Suchsystems")
    explanation: str | None = Field(None, description="Optionale Erklärung, warum das Ergebnis gefunden wurde")
    metadata: dict[str, Any] = Field(default_factory=dict, description="Zusätzliche Metadaten zum Suchergebnis")
