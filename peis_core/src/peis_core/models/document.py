from datetime import datetime
from typing import Any
from pydantic import Field
from peis_core.models.common import EntityModel, EntityID


class Document(EntityModel):
    """
    Repräsentiert ein verarbeitetes Informationsobjekt innerhalb von PEIS.

    Ein Document beschreibt nicht nur Inhalt, sondern auch Herkunft,
    Verarbeitung und epistemische Bewertung.
    """

    # =========================
    # Core Content
    # =========================

    title: str = Field(
        ...,
        min_length=1,
        description="Titel des Dokuments"
    )

    content: str = Field(
        ...,
        min_length=1,
        description="Vollständiger Textinhalt"
    )


    # =========================
    # Provenance / Origin
    # =========================

    source_id: EntityID | None = Field(
        None,
        description="Referenz auf die ursprüngliche Quelle"
    )

    source_url: str | None = Field(
        None,
        description="Ursprungs-URL"
    )

    author: str | None = Field(
        None,
        description="Autor oder Urheber der Information"
    )

    publisher: str | None = Field(
        None,
        description="Herausgebende Organisation oder Plattform"
    )


    # =========================
    # Temporal Information
    # =========================

    publication_date: datetime | None = Field(
        None,
        description="Zeitpunkt der ursprünglichen Veröffentlichung"
    )

    retrieved_at: datetime | None = Field(
        None,
        description="Zeitpunkt des Abrufs durch PEIS"
    )


    # =========================
    # Processing Information
    # =========================

    ingestion_method: str | None = Field(
        None,
        description=(
            "Methode der Aufnahme, z.B. html, pdf, rss, manual"
        )
    )

    processing_version: str | None = Field(
        None,
        description="Version der Verarbeitungspipeline"
    )

    content_hash: str | None = Field(
        None,
        description=(
            "Hash des Inhalts zur Erkennung von Duplikaten "
            "und Änderungen"
        )
    )


    # =========================
    # Epistemic Assessment
    # =========================

    confidence_score: float | None = Field(
        None,
        ge=0.0,
        le=1.0,
        description=(
            "Interne Vertrauensbewertung von PEIS "
            "(0 = unsicher, 1 = vollständig vertrauenswürdig)"
        )
    )

    reliability_score: float | None = Field(
        None,
        ge=0.0,
        le=1.0,
        description=(
            "Bewertung der Zuverlässigkeit der Quelle"
        )
    )

    evidence_level: str | None = Field(
        None,
        description=(
            "Grad der Evidenz, z.B. "
            "primary_source, secondary_source, opinion"
        )
    )

    verification_status: str | None = Field(
        None,
        description=(
            "Verifikationsstatus, z.B. "
            "unverified, verified, disputed"
        )
    )


    # =========================
    # Classification
    # =========================

    language: str = Field(
        ...,
        description="Sprachcode (z.B. 'de', 'en')"
    )


    topics: list[str] = Field(
        default_factory=list,
        description="Semantische Themenzuordnung"
    )


    # =========================
    # Extensible Metadata
    # =========================

    metadata: dict[str, Any] = Field(
        default_factory=dict,
        description="Erweiterbare Zusatzinformationen"
    )
