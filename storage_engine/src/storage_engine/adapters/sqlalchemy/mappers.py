import json
from typing import Any, Optional
from uuid import UUID

from peis_core.models import (
    Source,
    SourceType,
    Document,
    Claim,
    ClaimType,
    ClaimStatus,
    Evidence,
    EvidenceType,
    EvidenceRelation,
    SourceEvaluation,
    ResearchReport,
)
from storage_engine.adapters.sqlalchemy.orm_models import (
    SourceORM,
    DocumentORM,
    ClaimORM,
    EvidenceORM,
    EvaluationResultORM,
    ReportORM,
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


def _from_json_list(val: Optional[str]) -> list:
    if not val:
        return []
    try:
        res = json.loads(val)
        return res if isinstance(res, list) else []
    except Exception:
        return []


class DomainMapper:
    """
    Lossless Bidirectional Mapper between canonical Pydantic Domain Entities and SQLAlchemy ORM Models.
    """

    # --- SOURCE ---
    @staticmethod
    def source_to_orm(domain_obj: Source) -> SourceORM:
        return SourceORM(
            id=str(domain_obj.id),
            name=domain_obj.name,
            url=domain_obj.url,
            source_type=domain_obj.source_type.value,
            description=domain_obj.description,
            created_at=domain_obj.created_at,
            updated_at=domain_obj.updated_at,
        )

    @staticmethod
    def orm_to_source(orm: SourceORM) -> Source:
        return Source(
            id=UUID(orm.id),
            created_at=orm.created_at,
            updated_at=orm.updated_at,
            name=orm.name,
            url=orm.url,
            source_type=SourceType(orm.source_type),
            description=orm.description,
        )

    # --- DOCUMENT ---
    @staticmethod
    def document_to_orm(domain_obj: Document) -> DocumentORM:
        return DocumentORM(
            id=str(domain_obj.id),
            source_id=str(domain_obj.source_id) if domain_obj.source_id else None,
            title=domain_obj.title,
            content=domain_obj.content,
            source_url=domain_obj.source_url,
            author=domain_obj.author,
            publisher=domain_obj.publisher,
            publication_date=domain_obj.publication_date,
            retrieved_at=domain_obj.retrieved_at,
            ingestion_method=domain_obj.ingestion_method,
            processing_version=domain_obj.processing_version,
            content_hash=domain_obj.content_hash,
            confidence_score=domain_obj.confidence_score,
            reliability_score=domain_obj.reliability_score,
            evidence_level=domain_obj.evidence_level,
            verification_status=domain_obj.verification_status,
            language=domain_obj.language,
            topics_json=_to_json(domain_obj.topics),
            metadata_json=_to_json(domain_obj.metadata),
            created_at=domain_obj.created_at,
            updated_at=domain_obj.updated_at,
        )

    @staticmethod
    def orm_to_document(orm: DocumentORM) -> Document:
        return Document(
            id=UUID(orm.id),
            created_at=orm.created_at,
            updated_at=orm.updated_at,
            title=orm.title,
            content=orm.content,
            source_id=UUID(orm.source_id) if orm.source_id else None,
            source_url=orm.source_url,
            author=orm.author,
            publisher=orm.publisher,
            publication_date=orm.publication_date,
            retrieved_at=orm.retrieved_at,
            ingestion_method=orm.ingestion_method,
            processing_version=orm.processing_version,
            content_hash=orm.content_hash,
            confidence_score=orm.confidence_score,
            reliability_score=orm.reliability_score,
            evidence_level=orm.evidence_level,
            verification_status=orm.verification_status,
            language=orm.language,
            topics=_from_json_list(orm.topics_json),
            metadata=_from_json(orm.metadata_json),
        )

    # --- CLAIM ---
    @staticmethod
    def claim_to_orm(domain_obj: Claim) -> ClaimORM:
        return ClaimORM(
            id=str(domain_obj.id),
            statement=domain_obj.statement,
            claim_type=domain_obj.claim_type.value,
            status=domain_obj.status.value,
            document_id=str(domain_obj.document_id) if domain_obj.document_id else None,
            extraction_confidence=domain_obj.extraction_confidence,
            created_at=domain_obj.created_at,
            updated_at=domain_obj.updated_at,
        )

    @staticmethod
    def orm_to_claim(orm: ClaimORM) -> Claim:
        return Claim(
            id=UUID(orm.id),
            created_at=orm.created_at,
            updated_at=orm.updated_at,
            statement=orm.statement,
            claim_type=ClaimType(orm.claim_type),
            status=ClaimStatus(orm.status),
            document_id=UUID(orm.document_id) if orm.document_id else None,
            extraction_confidence=orm.extraction_confidence,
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
            evidence_type=domain_obj.evidence_type.value,
            relation=domain_obj.relation.value,
            evidence_strength=domain_obj.evidence_strength,
            metadata_json=_to_json(domain_obj.metadata),
            created_at=domain_obj.created_at,
            updated_at=domain_obj.updated_at,
        )

    @staticmethod
    def orm_to_evidence(orm: EvidenceORM) -> Evidence:
        return Evidence(
            id=UUID(orm.id),
            created_at=orm.created_at,
            updated_at=orm.updated_at,
            claim_id=UUID(orm.claim_id) if orm.claim_id else None,
            source_id=UUID(orm.source_id) if orm.source_id else None,
            document_id=UUID(orm.document_id) if orm.document_id else None,
            text=orm.text,
            evidence_type=EvidenceType(orm.evidence_type),
            relation=EvidenceRelation(orm.relation),
            evidence_strength=orm.evidence_strength,
            metadata=_from_json(orm.metadata_json),
        )

    # --- EVALUATION ---
    @staticmethod
    def evaluation_to_orm(domain_obj: SourceEvaluation) -> EvaluationResultORM:
        return EvaluationResultORM(
            id=str(domain_obj.id),
            source_id=str(domain_obj.source_id),
            overall_score=domain_obj.overall_score,
            transparency_score=domain_obj.transparency_score,
            methodology_score=domain_obj.methodology_score,
            rhetorical_quality_score=domain_obj.rhetorical_quality_score,
            evaluation_method=domain_obj.evaluation_method,
            evaluator=domain_obj.evaluator,
            notes_json=_to_json(domain_obj.notes),
            created_at=domain_obj.created_at,
            updated_at=domain_obj.updated_at,
        )

    @staticmethod
    def orm_to_evaluation(orm: EvaluationResultORM) -> SourceEvaluation:
        return SourceEvaluation(
            id=UUID(orm.id),
            created_at=orm.created_at,
            updated_at=orm.updated_at,
            source_id=UUID(orm.source_id),
            overall_score=orm.overall_score,
            transparency_score=orm.transparency_score,
            methodology_score=orm.methodology_score,
            rhetorical_quality_score=orm.rhetorical_quality_score,
            evaluation_method=orm.evaluation_method,
            evaluator=orm.evaluator,
            notes=_from_json_list(orm.notes_json),
        )

    # --- REPORT ---
    @staticmethod
    def report_to_orm(domain_obj: ResearchReport) -> ReportORM:
        return ReportORM(
            id=str(domain_obj.id),
            question=domain_obj.question,
            summary=domain_obj.summary,
            claim_ids_json=_to_json([str(c_id) for c_id in domain_obj.claim_ids]),
            evidence_ids_json=_to_json([str(e_id) for e_id in domain_obj.evidence_ids]),
            source_ids_json=_to_json([str(s_id) for s_id in domain_obj.source_ids]),
            uncertainties_json=_to_json(domain_obj.uncertainties),
            created_at=domain_obj.created_at,
            updated_at=domain_obj.updated_at,
        )

    @staticmethod
    def orm_to_report(orm: ReportORM) -> ResearchReport:
        claim_ids = [UUID(i) for i in _from_json_list(orm.claim_ids_json)]
        evidence_ids = [UUID(i) for i in _from_json_list(orm.evidence_ids_json)]
        source_ids = [UUID(i) for i in _from_json_list(orm.source_ids_json)]
        uncertainties = _from_json_list(orm.uncertainties_json)

        return ResearchReport(
            id=UUID(orm.id),
            created_at=orm.created_at,
            updated_at=orm.updated_at,
            question=orm.question,
            summary=orm.summary,
            claim_ids=claim_ids,
            evidence_ids=evidence_ids,
            source_ids=source_ids,
            uncertainties=uncertainties,
        )