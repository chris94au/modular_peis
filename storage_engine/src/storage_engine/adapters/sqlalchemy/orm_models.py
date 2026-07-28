from datetime import datetime, timezone
import uuid
from typing import List, Optional

from sqlalchemy import String, Text, Float, Boolean, DateTime, ForeignKey, Integer
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class SourceORM(Base):
    __tablename__ = "sources"

    id: Mapped[str] = mapped_column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid.uuid4())
    )
    url: Mapped[Optional[str]] = mapped_column(String(2048), nullable=True)
    title: Mapped[Optional[str]] = mapped_column(String(512), nullable=True)
    author: Mapped[Optional[str]] = mapped_column(String(256), nullable=True)
    publisher: Mapped[Optional[str]] = mapped_column(String(256), nullable=True)
    publish_date: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    source_type: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    reliability_score: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    metadata_json: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.now(timezone.utc))

    documents: Mapped[List["DocumentORM"]] = relationship(
        "DocumentORM",
        back_populates="source",
        cascade="all, delete-orphan"
    )

    evaluations: Mapped[List["EvaluationResultORM"]] = relationship(
        "EvaluationResultORM",
        back_populates="source",
        cascade="all, delete-orphan"
    )


class DocumentORM(Base):
    __tablename__ = "documents"

    id: Mapped[str] = mapped_column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid.uuid4())
    )

    source_id: Mapped[Optional[str]] = mapped_column(
        String(36),
        ForeignKey("sources.id", ondelete="SET NULL"),
        nullable=True
    )

    title: Mapped[Optional[str]] = mapped_column(String(512), nullable=True)
    content: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    url: Mapped[Optional[str]] = mapped_column(String(2048), nullable=True)
    publication_date: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    author: Mapped[Optional[str]] = mapped_column(String(256), nullable=True)
    topics_json: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    metadata_json: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.now(timezone.utc))

    source: Mapped[Optional["SourceORM"]] = relationship(
        "SourceORM",
        back_populates="documents"
    )

    claims: Mapped[List["ClaimORM"]] = relationship(
        "ClaimORM",
        back_populates="document",
        cascade="all, delete-orphan",
        passive_deletes=True
    )


class ClaimORM(Base):
    __tablename__ = "claims"

    id: Mapped[str] = mapped_column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid.uuid4())
    )

    document_id: Mapped[Optional[str]] = mapped_column(
        String(36),
        ForeignKey("documents.id", ondelete="CASCADE"),
        nullable=True
    )

    statement: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    context: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    confidence: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    category: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    metadata_json: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.now(timezone.utc))

    document: Mapped[Optional["DocumentORM"]] = relationship(
        "DocumentORM",
        back_populates="claims"
    )

    evidences: Mapped[List["EvidenceORM"]] = relationship(
        "EvidenceORM",
        back_populates="claim",
        cascade="all, delete-orphan",
        passive_deletes=True
    )


class EvidenceORM(Base):
    __tablename__ = "evidences"

    id: Mapped[str] = mapped_column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid.uuid4())
    )

    claim_id: Mapped[Optional[str]] = mapped_column(
        String(36),
        ForeignKey("claims.id", ondelete="CASCADE"),
        nullable=True
    )

    source_id: Mapped[Optional[str]] = mapped_column(
        String(36),
        ForeignKey("sources.id", ondelete="SET NULL"),
        nullable=True
    )

    document_id: Mapped[Optional[str]] = mapped_column(
        String(36),
        ForeignKey("documents.id", ondelete="SET NULL"),
        nullable=True
    )

    text: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    relevance_score: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    supports: Mapped[Optional[bool]] = mapped_column(Boolean, nullable=True)
    metadata_json: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.now(timezone.utc))

    claim: Mapped[Optional["ClaimORM"]] = relationship(
        "ClaimORM",
        back_populates="evidences"
    )


class EvaluationResultORM(Base):
    __tablename__ = "evaluation_results"

    id: Mapped[str] = mapped_column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid.uuid4())
    )

    source_id: Mapped[Optional[str]] = mapped_column(
        String(36),
        ForeignKey("sources.id", ondelete="CASCADE"),
        nullable=True
    )

    overall_score: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    verdict: Mapped[Optional[str]] = mapped_column(String(256), nullable=True)
    summary: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.now(timezone.utc))

    source: Mapped[Optional["SourceORM"]] = relationship(
        "SourceORM",
        back_populates="evaluations"
    )

    items: Mapped[List["EvaluationItemORM"]] = relationship(
        "EvaluationItemORM",
        back_populates="evaluation",
        cascade="all, delete-orphan",
        passive_deletes=True
    )


class EvaluationItemORM(Base):
    __tablename__ = "evaluation_items"

    id: Mapped[str] = mapped_column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid.uuid4())
    )

    evaluation_id: Mapped[str] = mapped_column(
        String(36),
        ForeignKey("evaluation_results.id", ondelete="CASCADE")
    )

    criterion: Mapped[str] = mapped_column(String(256))
    score: Mapped[float] = mapped_column(Float)
    reasoning: Mapped[Optional[str]] = mapped_column(Text, nullable=True)

    evaluation: Mapped["EvaluationResultORM"] = relationship(
        "EvaluationResultORM",
        back_populates="items"
    )


class ReportORM(Base):
    __tablename__ = "reports"

    id: Mapped[str] = mapped_column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid.uuid4())
    )

    title: Mapped[str] = mapped_column(String(512))
    summary: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    metadata_json: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=lambda: datetime.now(timezone.utc))

    sections: Mapped[List["ReportSectionORM"]] = relationship(
        "ReportSectionORM",
        back_populates="report",
        cascade="all, delete-orphan",
        passive_deletes=True,
        order_by="ReportSectionORM.order"
    )


class ReportSectionORM(Base):
    __tablename__ = "report_sections"

    id: Mapped[str] = mapped_column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid.uuid4())
    )

    report_id: Mapped[str] = mapped_column(
        String(36),
        ForeignKey("reports.id", ondelete="CASCADE")
    )

    title: Mapped[str] = mapped_column(String(512))
    content: Mapped[str] = mapped_column(Text)
    order: Mapped[int] = mapped_column(Integer, default=0)
    section_type: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)

    report: Mapped["ReportORM"] = relationship(
        "ReportORM",
        back_populates="sections"
    )
