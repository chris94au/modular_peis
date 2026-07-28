from typing import Any
from pydantic import BaseModel, ConfigDict, Field


class RawDocument(BaseModel):
    """
    Transportobjekt für rohe, noch nicht verarbeitete Dokumentdaten.

    RawDocument ist kein PEIS Entity Model:
    - keine UUID
    - keine Timestamps
    - keine Persistenz

    Es dient ausschließlich als Eingangsschnittstelle
    für die Document Ingestion Pipeline.
    """

    model_config = ConfigDict(
        extra="forbid"
    )

    raw_text: str = Field(
        ...,
        min_length=1,
        description="Unverarbeiteter Dokumentinhalt (HTML, Text, OCR-Ausgabe etc.)"
    )

    url: str | None = Field(
        default=None,
        description="Optionale Ursprungs-URL des Dokuments"
    )

    metadata: dict[str, Any] = Field(
        default_factory=dict,
        description="Zusätzliche Eingangsinformationen wie Titel, Autor, Datum oder Quelle"
    )
