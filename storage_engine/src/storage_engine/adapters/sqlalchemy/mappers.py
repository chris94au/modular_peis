import json
from datetime import datetime
from typing import Any, Optional
from uuid import UUID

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
from storage_engine.adapters.sqlalchemy.orm_models import (
    SourceORM,
    DocumentORM,
    ClaimORM,
    EvidenceORM,
    EvaluationResultORM,
    EvaluationItemORM,
    ReportORM,
    ReportSectionORM,
)

def _to_json(val: Any) -> Optional[str]:
    if val is None:
        return None
    return json.dumps(val, default=str)

def _from_json(val: Optional[str]) -> Any:
    if not val:
        return {}
    try:
        return json.loads(val)
    except Exception:
        return {}

class DomainMapper:
    """
    Bidirectional Lossless Mapper between Pydantic Domain Entities and SQLAlchemy ORM Models.
    """

    # --- SOURCE ---
    @staticmethod
    def source_to_orm(domain_obj: Source) -> SourceORM:
        return SourceORM(
            id=str(domain_obj.id),
            url=domain_obj.url,
            title=domain_obj.title,
            author=domain_obj.author,
            publisher=domain_obj.publisher,
            publish_date=domain_obj.publish_date,
            source_type=domain_obj.source_type,
            reliability_score=domain_obj.reliability_score,
            metadata_json=_to_json(domain_obj.metadata),
            created_at=domain_obj.created_at,
        )

    @staticmethod
    def orm_to_source(orm: SourceORM) -> Source:
        return Source(
            id=UUID(orm.id),
            url=orm.url,
            title=orm.title,
            author=orm.author,
            publisher=orm.publisher,
            publish_date=orm.publish_date,
            source_type=orm.source_type,
            reliability_score=orm.reliability_score,
            metadata=_from_json(orm.metadata_json),
            created_at=orm.created_at,
        )

    # --- DOCUMENT ---
    @staticmethod
    def document_to_orm(domain_obj: Document) -> DocumentORM:
        return DocumentORM(
            id=str(domain_obj.id),
            source_id=str(domain_obj.source_id) if domain_obj.source_id else None,
            title=domain_obj.title,
            content=domain_obj.content,
            url=domain_obj.url,
            publication_date=domain_obj.publication_date,
            author=domain_obj.author,
            topics_json=_to_json(domain_obj.topics),
            metadata_json=_to_json(domain_obj.metadata),
            created_at=domain_obj.created_at,
        )

    @staticmethod
    def orm_to_document(orm: DocumentORM) -> Document:
        return Document(
            id=UUID(orm.id),
            source_id=UUID(orm.source_id) if orm.source_id else None,
            title=orm.title,
            content=orm.content,
            url=orm.url,
            publication_date=orm.publication_date,
            author=orm.author,
            topics=_from_json(orm.topics_json) or [],
            metadata=_from_json(orm.metadata_json),
            created_at=orm.created_at,
        )

    # --- CLAIM ---
    @staticmethod
    def claim_to_orm(domain_obj: Claim) -> ClaimORM:
        return ClaimORM(
            id=str(domain_obj.id),
            document_id=str(domain_obj.document_id) if domain_obj.document_id else None,
            statement=domain_obj.statement,
            context=domain_obj.context,
            confidence=domain_obj.confidence,
            category=domain_obj.category,
            metadata_json=_to_json(domain_obj.metadata),
            created_at=domain_obj.created_at,
        )

    @staticmethod
    def orm_to_claim(orm: ClaimORM) -> Claim:
        evidences = [DomainMapper.orm_to_evidence(e) for e in (orm.evidences or [])]
        return Claim(
            id=UUID(orm.id),
            document_id=UUID(orm.document_id) if orm.document_id else None,
            statement=orm.statement,
            context=orm.context,
            confidence=orm.confidence,
            category=orm.category,
            metadata=_from_json(orm.metadata_json),
            created_at=orm.created_at,
            evidences=evidences,
        )

    # --- EVIDENCE ---
    @staticmethod
    def evidence_to_orm(domain_obj: Evidence) -> EvidenceORM:
        return EvidenceORM(
            id=str(domain_obj.id),
            claim_id=str(domain_obj.claim_id) if domain_obj.claim_id else None,
            source_id=str(domain_obj.source_id) if domain_obj.source_id else None,
            document_id=str(domain_obj.document_id) if domain_obj.document_id else None,
            text=domain_obj.text,
            relevance_score=domain_obj.relevance_score,
            supports=domain_obj.supports,
            metadata_json=_to_json(domain_obj.metadata),
            created_at=domain_obj.created_at,
        )

    @staticmethod
    def orm_to_evidence(orm: EvidenceORM) -> Evidence:
        return Evidence(
            id=UUID(orm.id),
            claim_id=UUID(orm.claim_id) if orm.claim_id else None,
            source_id=UUID(orm.source_id) if orm.source_id else None,
            document_id=UUID(orm.document_id) if orm.document_id else None,
            text=orm.text,
            relevance_score=orm.relevance_score,
            supports=orm.supports,
            metadata=_from_json(orm.metadata_json),
            created_at=orm.created_at,
        )

    # --- EVALUATION ---
    @staticmethod
    def evaluation_to_orm(domain_obj: EvaluationResult) -> EvaluationResultORM:
        orm_items = []
        for item in domain_obj.items:
            orm_items.append(
                EvaluationItemORM(
                    id=str(item.id),
                    evaluation_id=str(domain_obj.id),
                    criterion=item.criterion,
                    score=item.score,
                    reasoning=item.reasoning,
                )
            )

        return EvaluationResultORM(
            id=str(domain_obj.id),
            source_id=str(domain_obj.source_id) if domain_obj.source_id else None,
            overall_score=domain_obj.overall_score,
            verdict=domain_obj.verdict,
            summary=domain_obj.summary,
            created_at=domain_obj.created_at,
            items=orm_items,
        )

    @staticmethod
    def orm_to_evaluation(orm: EvaluationResultORM) -> EvaluationResult:
        items = []
        for item in orm.items or []:
            items.append(
                EvaluationItem(
                    id=UUID(item.id),
                    evaluation_id=UUID(item.evaluation_id) if item.evaluation_id else None,
                    criterion=item.criterion,
                    score=item.score,
                    reasoning=item.reasoning,
                )
            )

        return EvaluationResult(
            id=UUID(orm.id),
            source_id=UUID(orm.source_id) if orm.source_id else None,
            overall_score=orm.overall_score,
            verdict=orm.verdict,
            summary=orm.summary,
            created_at=orm.created_at,
            items=items,
        )

    # --- REPORT ---
    @staticmethod
    def report_to_orm(domain_obj: Report) -> ReportORM:
        orm_sections = []
        for idx, sec in enumerate(domain_obj.sections):
            orm_sections.append(
                ReportSectionORM(
                    id=str(sec.id),
                    report_id=str(domain_obj.id),
                    title=sec.title,
                    content=sec.content,
                    order=sec.order if sec.order is not None else idx,
                    section_type=sec.section_type,
                )
            )

        return ReportORM(
            id=str(domain_obj.id),
            title=domain_obj.title,
            summary=domain_obj.summary,
            metadata_json=_to_json(domain_obj.metadata),
            created_at=domain_obj.created_at,
            sections=orm_sections,
        )

    @staticmethod
    def orm_to_report(orm: ReportORM) -> Report:
        sections = []
        sorted_sections = sorted(orm.sections or [], key=lambda s: s.order if s.order is not None else 0)
        for sec in sorted_sections:
            sections.append(
                ReportSection(
                    id=UUID(sec.id),
                    report_id=UUID(sec.report_id) if sec.report_id else None,
                    title=sec.title,
                    content=sec.content,
                    order=sec.order,
                    section_type=sec.section_type,
                )
            )

        return Report(
            id=UUID(orm.id),
            title=orm.title,
            summary=orm.summary,
            metadata=_from_json(orm.metadata_json),
            created_at=orm.created_at,
            sections=sections,
        )
