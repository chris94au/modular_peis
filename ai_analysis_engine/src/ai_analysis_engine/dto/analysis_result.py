from pydantic import BaseModel, ConfigDict, Field

from peis_core.models.claim import Claim


class Argument(BaseModel):
    """
    Repräsentiert eine extrahierte Argumentstruktur.
    """

    model_config = ConfigDict(extra="forbid")

    premise: str = Field(
        ...,
        min_length=1,
        description="Prämisse des Arguments"
    )

    conclusion: str = Field(
        ...,
        min_length=1,
        description="Schlussfolgerung des Arguments"
    )

    confidence: float = Field(
        ...,
        ge=0.0,
        le=1.0,
        description="Konfidenz der Argumentextraktion"
    )


class AnalysisResult(BaseModel):
    """
    Vollständiges Ergebnis einer epistemischen Analyse.

    Enthält:
    - Zusammenfassung
    - extrahierte Claims
    - Argumentstrukturen
    """

    model_config = ConfigDict(
        extra="forbid",
        arbitrary_types_allowed=True,
    )

    summary: str = Field(
        ...,
        min_length=1,
        description="Zusammenfassung der Analyse",
    )

    claims: list[Claim] = Field(
        default_factory=list,
        description="Extrahierte Claims",
    )

    arguments: list[Argument] = Field(
        default_factory=list,
        description="Extrahierte Argumentstrukturen",
    )
