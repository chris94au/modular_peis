from enum import Enum
from pydantic import Field
from peis_core.models.common import EntityModel

class SourceType(str, Enum):
    """Kategorisierung der Informationsquelle."""
    NEWS = "NEWS"
    SCIENTIFIC_JOURNAL = "SCIENTIFIC_JOURNAL"
    GOVERNMENT = "GOVERNMENT"
    BLOG = "BLOG"
    DATABASE = "DATABASE"
    OTHER = "OTHER"

class Source(EntityModel):
    """Repräsentiert eine Informationsquelle."""
    name: str = Field(..., min_length=1, description="Name oder Bezeichnung der Quelle")
    url: str = Field(..., description="Haupt-URL der Quelle")
    source_type: SourceType = Field(..., description="Kategorisierung der Quelle")
    description: str | None = Field(None, description="Optionale Beschreibung")
