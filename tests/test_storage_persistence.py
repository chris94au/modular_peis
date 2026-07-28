from datetime import datetime, timezone
import uuid
import pytest

from peis_core.models.domain import (
    Source,
    Document,
    Claim,
    Evidence,
    EvaluationItem,
    EvaluationResult,
    ReportSection,
    Report,
)
from storage_engine.adapters.sqlalchemy.sqlite_provider import SQLiteStorageProvider

def test_full_domain_to_orm_to_db_roundtrip(tmp_path):
    db_file = tmp_path / "test_peis_storage.db"
    db_url = f"sqlite:///{db_file}"

    source_id = uuid.uuid4()
    doc_id = uuid.uuid4()
    claim_id = uuid.uuid4()
    evidence_id = uuid.uuid4()
    eval_id = uuid.uuid4()
    eval_item_id = uuid.uuid4()
    report_id = uuid.uuid4()
    sec1_id = uuid.uuid4()
    sec2_id = uuid.uuid4()

    now = datetime.now(timezone.utc)

    source = Source(
        id=source_id,
        url="https://example.com/article",
        title="Example Source",
        author="Alice Doe",
        publisher="Tech Publishing",
        publish_date=now,
        source_type="journal",
        reliability_score=0.95,
        metadata={"peer_reviewed": True},
        created_at=now,
    )

    doc = Document(
        id=doc_id,
        source_id=source_id,
        title="Quantum Computing Advances",
        content="Full content of quantum paper...",
        url="https://example.com/article",
        publication_date=now,
        author="Alice Doe",
        topics=["quantum", "physics"],
        metadata={"word_count": 1200},
        created_at=now,
    )

    claim = Claim(
        id=claim_id,
        document_id=doc_id,
        statement="Quantum supremacy was achieved in 2024.",
        context="Benchmarking section",
        confidence=0.88,
        category="factual_claim",
        metadata={"verified": True},
        created_at=now,
    )

    evidence = Evidence(
        id=evidence_id,
        claim_id=claim_id,
        source_id=source_id,
        document_id=doc_id,
        text="Experimental data shows 100x speedup.",
        relevance_score=0.92,
        supports=True,
        metadata={"benchmark_run": 42},
        created_at=now,
    )

    eval_item = EvaluationItem(
        id=eval_item_id,
        evaluation_id=eval_id,
        criterion="authority",
        score=0.95,
        reasoning="Published in top tier journal.",
    )

    evaluation = EvaluationResult(
        id=eval_id,
        source_id=source_id,
        overall_score=0.9,
        verdict="highly_reliable",
        summary="Verified source credentials.",
        created_at=now,
        items=[eval_item],
    )

    sec1 = ReportSection(
        id=sec1_id,
        report_id=report_id,
        title="Introduction",
        content="Introductory remarks.",
        order=1,
        section_type="intro",
    )

    sec2 = ReportSection(
        id=sec2_id,
        report_id=report_id,
        title="Analysis",
        content="Detailed breakdown.",
        order=2,
        section_type="body",
    )

    report = Report(
        id=report_id,
        title="State of Quantum Technology",
        summary="Executive overview...",
        metadata={"author_id": "analyst_1"},
        created_at=now,
        sections=[sec1, sec2],
    )

    # Step 1: Speichere Pydantic Entities in SQLite-Dateidatenbank via Transaktion
    storage1 = SQLiteStorageProvider(connection_string=db_url)
    with storage1.transaction():
        storage1.save_source(source)
        storage1.save_document(doc)
        storage1.save_claim(claim)
        storage1.save_evidence([evidence])
        storage1.save_evaluation(evaluation)
        storage1.save_report(report)

    # Schließe DB-Verbindungen vollständig
    storage1.engine.dispose()

    # Step 2: Erzeuge NEUE Storage-Instanz auf derselben SQLite-Datei
    storage2 = SQLiteStorageProvider(connection_string=db_url)

    # Step 3: Lade Entitäten und verifiziere Typen & Beziehungen (Domain -> ORM -> DB -> ORM -> Domain)
    loaded_src = storage2.get_source(source_id)
    assert isinstance(loaded_src, Source)
    assert loaded_src.id == source_id
    assert loaded_src.url == "https://example.com/article"
    assert loaded_src.metadata["peer_reviewed"] is True

    loaded_doc = storage2.get_document(doc_id)
    assert isinstance(loaded_doc, Document)
    assert loaded_doc.id == doc_id
    assert loaded_doc.source_id == source_id
    assert "quantum" in loaded_doc.topics

    loaded_claim = storage2.get_claim(claim_id)
    assert isinstance(loaded_claim, Claim)
    assert loaded_claim.id == claim_id
    assert loaded_claim.statement == "Quantum supremacy was achieved in 2024."
    assert len(loaded_claim.evidences) == 1
    assert isinstance(loaded_claim.evidences[0], Evidence)
    assert loaded_claim.evidences[0].id == evidence_id
    assert loaded_claim.evidences[0].supports is True

    loaded_eval = storage2.get_evaluation(eval_id)
    assert isinstance(loaded_eval, EvaluationResult)
    assert loaded_eval.id == eval_id
    assert loaded_eval.overall_score == 0.9
    assert len(loaded_eval.items) == 1
    assert isinstance(loaded_eval.items[0], EvaluationItem)
    assert loaded_eval.items[0].criterion == "authority"

    loaded_report = storage2.get_report(report_id)
    assert isinstance(loaded_report, Report)
    assert loaded_report.id == report_id
    assert len(loaded_report.sections) == 2
    assert isinstance(loaded_report.sections[0], ReportSection)
    assert loaded_report.sections[0].title == "Introduction"
    assert loaded_report.sections[1].title == "Analysis"

    storage2.engine.dispose()

def test_sqlite_foreign_key_cascade(tmp_path):
    db_file = tmp_path / "test_fk_cascade.db"
    db_url = f"sqlite:///{db_file}"

    storage = SQLiteStorageProvider(connection_string=db_url)

    doc_id = uuid.uuid4()
    claim_id = uuid.uuid4()

    doc = Document(
        id=doc_id,
        title="Doc with Claim",
    )

    claim = Claim(
        id=claim_id,
        document_id=doc_id,
        statement="Test Claim",
    )

    # Daten speichern
    with storage.transaction():
        storage.save_document(doc)
        storage.save_claim(claim)

    # Existenz prüfen
    assert storage.get_document(doc_id) is not None
    assert storage.get_claim(claim_id) is not None

    # Prüfen, dass SQLite Foreign Keys wirklich aktiviert sind
    session = storage.SessionLocal()
    try:
        result = session.execute(
            "PRAGMA foreign_keys"
        ).scalar()

        assert result == 1, "SQLite Foreign Keys sind nicht aktiviert"
    finally:
        session.close()

    # WICHTIG:
    # Direkter SQL DELETE, damit SQLite selbst CASCADE ausführt.
    # Kein SQLAlchemy ORM Delete!
    session = storage.SessionLocal()
    try:
        session.execute(
            """
            DELETE FROM documents
            WHERE id = :doc_id
            """,
            {
                "doc_id": str(doc_id)
            },
        )
        session.commit()
    finally:
        session.close()

    # Jetzt muss SQLite durch ON DELETE CASCADE den Claim entfernt haben
    assert storage.get_document(doc_id) is None
    assert storage.get_claim(claim_id) is None

    storage.engine.dispose()

def test_transaction_rollback(tmp_path):
    db_file = tmp_path / "test_rollback.db"
    db_url = f"sqlite:///{db_file}"
    storage = SQLiteStorageProvider(connection_string=db_url)

    src_id = uuid.uuid4()
    source = Source(id=src_id, url="https://rollback.test", title="Rollback Test")

    # Fehler provoziert Rollback im UoW-Block
    with pytest.raises(RuntimeError):
        with storage.transaction():
            storage.save_source(source)
            raise RuntimeError("Pipeline-Fehler")

    # Keine unvollständig geschriebenen Daten
    assert storage.get_source(src_id) is None

    storage.engine.dispose()

