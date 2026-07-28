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
    SourceEvaluation,
    ResearchReport,
)
from storage_engine.adapters.sqlalchemy.sqlite_provider import SQLiteStorageProvider


@pytest.fixture
def storage():
    # In-Memory SQLite Provider für isolierten Testlauf
    provider = SQLiteStorageProvider("sqlite:///:memory:")
    return provider


def test_source_crud(storage):
    now = datetime.now(timezone.utc)
    source = Source(
        id=uuid4(),
        created_at=now,
        updated_at=now,
        name="Nature Journal",
        url="https://nature.com",
        source_type=SourceType.SCIENTIFIC_JOURNAL,
        description="Scientific publication platform"
    )
    
    storage.save_source(source)
    fetched = storage.get_source(source.id)
    
    assert fetched is not None
    assert fetched.id == source.id
    assert fetched.name == "Nature Journal"
    assert fetched.source_type == SourceType.SCIENTIFIC_JOURNAL
    assert fetched.url == "https://nature.com"


def test_document_crud_and_search(storage):
    now = datetime.now(timezone.utc)
    
    source = Source(
        id=uuid4(),
        created_at=now,
        updated_at=now,
        name="Tech Research Institute",
        url="https://tech-research.org",
        source_type=SourceType.OTHER,
        description="Tech reports"
    )
    storage.save_source(source)

    doc1 = Document(
        id=uuid4(),
        created_at=now,
        updated_at=now,
        title="AI Advances in 2026",
        content="Deep neural network architectures have evolved significantly.",
        source_id=source.id,
        language="en",
        topics=["ai", "architecture"]
    )
    
    doc2 = Document(
        id=uuid4(),
        created_at=now,
        updated_at=now,
        title="Quantum Computing Breakthrough",
        content="Superconducting qubits achieved major stability improvements.",
        source_id=source.id,
        language="en",
        topics=["quantum"]
    )
    
    storage.save_documents([doc1, doc2])
    
    all_docs = storage.get_documents()
    assert len(all_docs) == 2
    
    fetched_doc = storage.get_document(doc1.id)
    assert fetched_doc is not None
    assert fetched_doc.title == "AI Advances in 2026"
    assert fetched_doc.topics == ["ai", "architecture"]
    
    # Suche testen
    search_results = storage.search_documents("Quantum")
    assert len(search_results) == 1
    assert search_results[0].id == doc2.id
    
    # Löschen testen
    assert storage.delete_document(doc1.id) is True
    assert storage.get_document(doc1.id) is None
    assert len(storage.get_documents()) == 1


def test_claim_and_evidence_crud(storage):
    now = datetime.now(timezone.utc)
    
    doc = Document(
        id=uuid4(),
        created_at=now,
        updated_at=now,
        title="Climate Report",
        content="Global temperatures increased by 1.2 degrees Celsius.",
        language="en"
    )
    storage.save_document(doc)
    
    claim = Claim(
        id=uuid4(),
        created_at=now,
        updated_at=now,
        statement="Global temperatures increased by 1.2 degrees Celsius.",
        claim_type=ClaimType.STATISTICAL,
        status=ClaimStatus.EVIDENCE_SUPPORTS,
        document_id=doc.id,
        extraction_confidence=0.95
    )
    storage.save_claim(claim)
    
    evidence = Evidence(
        id=uuid4(),
        created_at=now,
        updated_at=now,
        claim_id=claim.id,
        document_id=doc.id,
        text="Observational data from 2000 stations confirmed a 1.2C rise.",
        evidence_type=EvidenceType.STATISTICAL_DATA,
        relation=EvidenceRelation.SUPPORTS,
        evidence_strength=0.9
    )
    storage.save_evidence([evidence])
    
    fetched_claim = storage.get_claim(claim.id)
    assert fetched_claim is not None
    assert fetched_claim.statement == claim.statement
    assert fetched_claim.claim_type == ClaimType.STATISTICAL
    
    fetched_claims_for_doc = storage.get_claims(document_id=doc.id)
    assert len(fetched_claims_for_doc) == 1
    assert fetched_claims_for_doc[0].id == claim.id
    
    evidences = storage.get_evidences(claim_id=claim.id)
    assert len(evidences) == 1
    assert evidences[0].evidence_strength == 0.9
    assert evidences[0].relation == EvidenceRelation.SUPPORTS


def test_source_evaluation_crud(storage):
    now = datetime.now(timezone.utc)
    
    source = Source(
        id=uuid4(),
        created_at=now,
        updated_at=now,
        name="Science Daily",
        url="https://sciencedaily.com",
        source_type=SourceType.NEWS,
        description="Daily science news"
    )
    storage.save_source(source)
    
    evaluation = SourceEvaluation(
        id=uuid4(),
        created_at=now,
        updated_at=now,
        source_id=source.id,
        overall_score=0.88,
        transparency_score=0.9,
        methodology_score=0.85,
        rhetorical_quality_score=0.9,
        evaluation_method="rule_based_v1",
        evaluator="automated_evaluator",
        notes=["Good editorial transparency", "Includes primary sources"]
    )
    storage.save_evaluation(evaluation)
    
    fetched = storage.get_evaluation(evaluation.id)
    assert fetched is not None
    assert fetched.overall_score == 0.88
    assert fetched.notes == ["Good editorial transparency", "Includes primary sources"]


def test_research_report_crud(storage):
    now = datetime.now(timezone.utc)
    c_id = uuid4()
    s_id = uuid4()
    e_id = uuid4()
    
    report = ResearchReport(
        id=uuid4(),
        created_at=now,
        updated_at=now,
        question="What is the impact of renewable energy on grid stability?",
        summary="Renewable energy integration requires advanced grid balancing systems.",
        claim_ids=[c_id],
        evidence_ids=[e_id],
        source_ids=[s_id],
        uncertainties=["Long-term battery degradation statistics are incomplete."]
    )
    storage.save_report(report)
    
    fetched = storage.get_report(report.id)
    assert fetched is not None
    assert fetched.question == report.question
    assert fetched.claim_ids == [c_id]
    assert fetched.uncertainties == ["Long-term battery degradation statistics are incomplete."]


def test_pydantic_validation_integrity():
    now = datetime.now(timezone.utc)
    
    with pytest.raises(ValidationError):
        # Ungültiger overall_score > 1.0
        SourceEvaluation(
            id=uuid4(),
            created_at=now,
            updated_at=now,
            source_id=uuid4(),
            overall_score=1.5,
            transparency_score=0.9,
            methodology_score=0.8,
            rhetorical_quality_score=0.8,
            evaluation_method="test"
        )

    with pytest.raises(ValidationError):
        # Fehlender Pflichttitel
        Document(
            id=uuid4(),
            created_at=now,
            updated_at=now,
            content="Content without title",
            language="en"
        )


def test_transaction_rollback(storage):
    now = datetime.now(timezone.utc)
    source = Source(
        id=uuid4(),
        created_at=now,
        updated_at=now,
        name="Valid Source",
        url="https://valid.org",
        source_type=SourceType.BLOG
    )
    
    try:
        with storage.transaction():
            storage.save_source(source)
            # Provoziere einen Laufzeitfehler innerhalb der Transaktionsgrenze
            raise RuntimeError("Transaktionsfehler Simulation")
    except RuntimeError:
        pass

    # Quelle darf wegen Rollback nicht in der Datenbank existieren
    assert storage.get_source(source.id) is None