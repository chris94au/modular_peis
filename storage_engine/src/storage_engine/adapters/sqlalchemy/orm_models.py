from datetime import datetime, timezone
from sqlalchemy import (
    Column,
    String,
    Text,
    Float,
    DateTime,
    ForeignKey,
)
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()


class SourceORM(Base):
    __tablename__ = "sources"

    id = Column(String(36), primary_key=True)
    name = Column(String(255), nullable=False)
    url = Column(Text, nullable=False)
    source_type = Column(String(50), nullable=False)
    description = Column(Text, nullable=True)
    created_at = Column(DateTime, nullable=False, default=datetime.now(timezone.utc))
    updated_at = Column(DateTime, nullable=False, default=datetime.now(timezone.utc))


class DocumentORM(Base):
    __tablename__ = "documents"

    id = Column(String(36), primary_key=True)
    source_id = Column(String(36), ForeignKey("sources.id"), nullable=True)
    title = Column(String(255), nullable=False)
    content = Column(Text, nullable=False)
    source_url = Column(Text, nullable=True)
    author = Column(String(255), nullable=True)
    publisher = Column(String(255), nullable=True)
    publication_date = Column(DateTime, nullable=True)
    retrieved_at = Column(DateTime, nullable=True)
    ingestion_method = Column(String(50), nullable=True)
    processing_version = Column(String(50), nullable=True)
    content_hash = Column(String(64), nullable=True)
    confidence_score = Column(Float, nullable=True)
    reliability_score = Column(Float, nullable=True)
    evidence_level = Column(String(50), nullable=True)
    verification_status = Column(String(50), nullable=True)
    language = Column(String(10), nullable=False)
    topics_json = Column(Text, nullable=True)
    metadata_json = Column(Text, nullable=True)
    created_at = Column(DateTime, nullable=False, default=datetime.now(timezone.utc))
    updated_at = Column(DateTime, nullable=False, default=datetime.now(timezone.utc))

    source = relationship("SourceORM", backref="documents")


class ClaimORM(Base):
    __tablename__ = "claims"

    id = Column(String(36), primary_key=True)
    statement = Column(Text, nullable=False)
    claim_type = Column(String(50), nullable=False)
    status = Column(String(50), nullable=False)
    document_id = Column(String(36), ForeignKey("documents.id"), nullable=True)
    extraction_confidence = Column(Float, nullable=False)
    created_at = Column(DateTime, nullable=False, default=datetime.now(timezone.utc))
    updated_at = Column(DateTime, nullable=False, default=datetime.now(timezone.utc))

    document = relationship("DocumentORM", backref="claims")


class EvidenceORM(Base):
    __tablename__ = "evidences"

    id = Column(String(36), primary_key=True)
    claim_id = Column(String(36), ForeignKey("claims.id"), nullable=True)
    source_id = Column(String(36), ForeignKey("sources.id"), nullable=True)
    document_id = Column(String(36), ForeignKey("documents.id"), nullable=True)
    text = Column(Text, nullable=False)
    evidence_type = Column(String(50), nullable=False)
    relation = Column(String(50), nullable=False)
    evidence_strength = Column(Float, nullable=False)
    metadata_json = Column(Text, nullable=True)
    created_at = Column(DateTime, nullable=False, default=datetime.now(timezone.utc))
    updated_at = Column(DateTime, nullable=False, default=datetime.now(timezone.utc))

    claim = relationship("ClaimORM", backref="evidences")
    source = relationship("SourceORM")
    document = relationship("DocumentORM")


class EvaluationResultORM(Base):
    __tablename__ = "source_evaluations"

    id = Column(String(36), primary_key=True)
    source_id = Column(String(36), ForeignKey("sources.id"), nullable=False)
    overall_score = Column(Float, nullable=False)
    transparency_score = Column(Float, nullable=False)
    methodology_score = Column(Float, nullable=False)
    rhetorical_quality_score = Column(Float, nullable=False)
    evaluation_method = Column(String(100), nullable=False)
    evaluator = Column(String(255), nullable=True)
    notes_json = Column(Text, nullable=True)
    created_at = Column(DateTime, nullable=False, default=datetime.now(timezone.utc))
    updated_at = Column(DateTime, nullable=False, default=datetime.now(timezone.utc))

    source = relationship("SourceORM")


class ReportORM(Base):
    __tablename__ = "research_reports"

    id = Column(String(36), primary_key=True)
    question = Column(Text, nullable=False)
    summary = Column(Text, nullable=False)
    claim_ids_json = Column(Text, nullable=True)
    evidence_ids_json = Column(Text, nullable=True)
    source_ids_json = Column(Text, nullable=True)
    uncertainties_json = Column(Text, nullable=True)
    created_at = Column(DateTime, nullable=False, default=datetime.now(timezone.utc))
    updated_at = Column(DateTime, nullable=False, default=datetime.now(timezone.utc))