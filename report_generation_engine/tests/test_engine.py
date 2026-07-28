import pytest
from datetime import datetime, timezone
from uuid import uuid4
from pydantic import ValidationError

from peis_core.models import Claim, Evidence, Source
from peis_core.models.claim import  ClaimType, ClaimStatus
from peis_core.models.evidence import  EvidenceType, EvidenceRelation
from peis_core.models.source import  SourceType
from report_generation_engine import ReportGenerationEngine, ResearchData, ReportGenerationError

def get_now() -> datetime:
    return datetime.now(timezone.utc)

def test_report_generation_success() -> None:
    engine = ReportGenerationEngine()
    now = get_now()

    claim_id = uuid4()
    evidence_id = uuid4()
    source_id = uuid4()

    claim = Claim(
        id=claim_id,
        created_at=now,
        updated_at=now,
        statement="Die Inflation sinkt im Jahresvergleich.",
        claim_type=ClaimType.STATISTICAL,
        status=ClaimStatus.EVIDENCE_SUPPORTS,
        extraction_confidence=0.92
    )

    evidence = Evidence(
        id=evidence_id,
        created_at=now,
        updated_at=now,
        claim_id=claim_id,
        evidence_type=EvidenceType.STATISTIC,
        relation=EvidenceRelation.SUPPORTS,
        reference="Statistisches Bundesamt, Bericht Q2",
        evidence_strength=0.95
    )

    source = Source(
        id=source_id,
        created_at=now,
        updated_at=now,
        name="Destatis",
        url="https://destatis.de",
        source_type=SourceType.GOVERNMENT
    )

    data = ResearchData(
        question="Wie entwickelt sich die Inflation?",
        summary="Die vorliegenden Statistiken belegen einen rückläufigen Trend.",
        claims=[claim],
        evidence=[evidence],
        sources=[source],
        uncertainties=["Langfristige Stabilität ab Q4 unklar"]
    )

    report = engine.generate_report(data)

    assert report.question == "Wie entwickelt sich die Inflation?"
    assert report.summary == "Die vorliegenden Statistiken belegen einen rückläufigen Trend."
    assert report.claim_ids == [claim_id]
    assert report.evidence_ids == [evidence_id]
    assert report.source_ids == [source_id]
    assert report.uncertainties == ["Langfristige Stabilität ab Q4 unklar"]
    assert report.id is not None
    assert report.created_at is not None

def test_research_data_strict_validation() -> None:
    """Stellt sicher, dass ResearchData unbekannte Felder strikt ablehnt (extra='forbid')."""
    with pytest.raises(ValidationError):
        ResearchData(
            question="Test Frage",
            summary="Zusammenfassung",
            ungültiges_feld="soll fehlschlagen"
        )

def test_report_generation_without_entities() -> None:
    """
    Prüft, dass ein ResearchReport auch ohne referenzierte
    Claims, Evidence oder Sources erzeugt werden kann.
    """
    engine = ReportGenerationEngine()

    data = ResearchData(
        question="Testfrage ohne Forschungsdaten",
        summary="Keine zusätzlichen Entitäten vorhanden."
    )

    report = engine.generate_report(data)

    assert report.question == "Testfrage ohne Forschungsdaten"
    assert report.summary == "Keine zusätzlichen Entitäten vorhanden."
    assert report.claim_ids == []
    assert report.evidence_ids == []
    assert report.source_ids == []
    assert report.uncertainties == []
    assert report.id is not None
    assert report.created_at is not None


def test_research_data_is_immutable() -> None:
    """
    Prüft, dass ResearchData durch frozen=True nicht
    nach der Erstellung verändert werden kann.
    """
    data = ResearchData(
        question="Ursprüngliche Frage",
        summary="Ursprüngliche Zusammenfassung"
    )

    with pytest.raises(ValidationError):
        data.question = "Veränderte Frage"
