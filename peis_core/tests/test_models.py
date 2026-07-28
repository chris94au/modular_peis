import pytest
from datetime import datetime, timezone
from uuid import uuid4
from pydantic import ValidationError

from peis_core.models import (
    Document,
    Source,
    SourceType,
    Claim,
    ClaimType,
    ClaimStatus,
    Evidence,
    EvidenceType,
    EvidenceRelation,
    SearchRequest,
    SearchResult,
    SourceEvaluation,
    ResearchReport
)


def get_now():
    return datetime.now(timezone.utc)


def test_strict_models_extra_fields_forbidden():
    """Stellt sicher, dass alle Modelle unbekannte Felder strikt ablehnen."""
    now = get_now()
    uid = uuid4()

    with pytest.raises(ValidationError):
        Document(
            id=uid,
            created_at=now,
            updated_at=now,
            title="Test",
            content="Content",
            language="de",
            unknown_field="should_fail"
        )

    with pytest.raises(ValidationError):
        SearchRequest(
            query="test",
            limit=5,
            unknown_param=123
        )


def test_document_creation_valid():
    doc = Document(
        id=uuid4(),
        created_at=get_now(),
        updated_at=get_now(),
        title="Valid Test",
        content="Some content",
        language="de"
    )

    assert doc.title == "Valid Test"
    assert doc.metadata == {}


def test_claim_validation():
    claim = Claim(
        id=uuid4(),
        created_at=get_now(),
        updated_at=get_now(),
        statement="Inflation is rising",
        claim_type=ClaimType.STATISTICAL,
        status=ClaimStatus.UNVERIFIED,
        extraction_confidence=0.85
    )

    assert claim.status == ClaimStatus.UNVERIFIED
    assert claim.extraction_confidence == 0.85


def test_claim_evidence_status_values():
    """
    Stellt sicher, dass Claims nur gültige Evidenzstatus verwenden.
    """

    supported_claim = Claim(
        id=uuid4(),
        created_at=get_now(),
        updated_at=get_now(),
        statement="Evidence supports this statement",
        claim_type=ClaimType.FACTUAL,
        status=ClaimStatus.EVIDENCE_SUPPORTS,
        extraction_confidence=0.9
    )

    contradicted_claim = Claim(
        id=uuid4(),
        created_at=get_now(),
        updated_at=get_now(),
        statement="Evidence contradicts this statement",
        claim_type=ClaimType.FACTUAL,
        status=ClaimStatus.EVIDENCE_CONTRADICTS,
        extraction_confidence=0.9
    )

    conflict_claim = Claim(
        id=uuid4(),
        created_at=get_now(),
        updated_at=get_now(),
        statement="Evidence is conflicting",
        claim_type=ClaimType.CAUSAL,
        status=ClaimStatus.EVIDENCE_CONFLICT,
        extraction_confidence=0.9
    )

    assert supported_claim.status == ClaimStatus.EVIDENCE_SUPPORTS
    assert contradicted_claim.status == ClaimStatus.EVIDENCE_CONTRADICTS
    assert conflict_claim.status == ClaimStatus.EVIDENCE_CONFLICT


def test_claim_confidence_bounds():
    """Extraction confidence darf nur zwischen 0 und 1 liegen."""

    with pytest.raises(ValidationError):
        Claim(
            id=uuid4(),
            created_at=get_now(),
            updated_at=get_now(),
            statement="Test",
            claim_type=ClaimType.FACTUAL,
            status=ClaimStatus.EVIDENCE_SUPPORTS,
            extraction_confidence=1.2
        )


def test_evidence_validation():
    ev = Evidence(
        id=uuid4(),
        created_at=get_now(),
        updated_at=get_now(),
        claim_id=uuid4(),
        evidence_type=EvidenceType.STATISTIC,
        relation=EvidenceRelation.SUPPORTS,
        reference="Source X, Page 4",
        evidence_strength=0.9
    )

    assert ev.evidence_strength == 0.9
    assert ev.relation == EvidenceRelation.SUPPORTS


def test_research_report_decoupled_ids():
    report = ResearchReport(
        id=uuid4(),
        created_at=get_now(),
        updated_at=get_now(),
        question="What is the impact?",
        summary="Summary of findings",
        claim_ids=[uuid4(), uuid4()],
        evidence_ids=[uuid4()],
        source_ids=[uuid4()]
    )

    assert len(report.claim_ids) == 2
    assert len(report.evidence_ids) == 1


def test_source_evaluation_validation():
    evaluation = SourceEvaluation(
        id=uuid4(),
        created_at=get_now(),
        updated_at=get_now(),
        source_id=uuid4(),
        overall_score=0.8,
        transparency_score=0.9,
        methodology_score=0.7,
        language_score=0.95,
        evaluation_method="rule_based_v1",
        notes=["Good structure"]
    )

    assert evaluation.evaluation_method == "rule_based_v1"

    with pytest.raises(ValidationError):
        SourceEvaluation(
            id=uuid4(),
            created_at=get_now(),
            updated_at=get_now(),
            source_id=uuid4(),
            overall_score=1.5,
            transparency_score=0.5,
            methodology_score=0.5,
            language_score=0.5,
            evaluation_method="test"
        )
