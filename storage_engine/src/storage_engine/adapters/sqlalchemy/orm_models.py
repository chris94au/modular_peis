from datetime import datetime
from uuid import UUID
from typing import Any

from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import (
    String,
    Text,
    DateTime,
    JSON
)

from sqlalchemy.types import TypeDecorator, CHAR

try:
    from sqlalchemy.dialects.postgresql import UUID as PG_UUID
except ImportError:
    PG_UUID = None


class Base(DeclarativeBase):
    pass


class GUID(TypeDecorator):
    """
    Plattformunabhängiger UUID Typ.
    SQLite -> CHAR(36)
    PostgreSQL -> native UUID
    """

    impl = CHAR
    cache_ok = True

    def load_dialect_impl(self, dialect):

        if dialect.name == "postgresql" and PG_UUID:
            return dialect.type_descriptor(
                PG_UUID(as_uuid=True)
            )

        return dialect.type_descriptor(
            CHAR(36)
        )

    def process_bind_param(self, value, dialect):

        if value is None:
            return None

        return str(value)

    def process_result_value(self, value, dialect):

        if value is None:
            return None

        return UUID(str(value))


class DocumentORM(Base):

    __tablename__ = "documents"

    id: Mapped[UUID] = mapped_column(
        GUID(),
        primary_key=True
    )

    title: Mapped[str] = mapped_column(
        String(500),
        nullable=False
    )

    content: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )


    # Provenance

    source_id: Mapped[UUID | None] = mapped_column(
        GUID(),
        nullable=True
    )

    source_url: Mapped[str | None] = mapped_column(
        String(1000)
    )

    author: Mapped[str | None] = mapped_column(
        String(500)
    )

    publisher: Mapped[str | None] = mapped_column(
        String(500)
    )


    # Temporal

    publication_date: Mapped[datetime | None] = mapped_column(
        DateTime
    )

    retrieved_at: Mapped[datetime | None] = mapped_column(
        DateTime
    )


    # Processing

    ingestion_method: Mapped[str | None] = mapped_column(
        String(100)
    )

    processing_version: Mapped[str | None] = mapped_column(
        String(100)
    )

    content_hash: Mapped[str | None] = mapped_column(
        String(128)
    )


    # Epistemic

    confidence_score: Mapped[float | None]

    reliability_score: Mapped[float | None]

    evidence_level: Mapped[str | None] = mapped_column(
        String(100)
    )

    verification_status: Mapped[str | None] = mapped_column(
        String(100)
    )


    # Classification

    language: Mapped[str] = mapped_column(
        String(10),
        nullable=False
    )

    topics: Mapped[list[str]] = mapped_column(
        JSON,
        nullable=False,
        default=list
    )


    metadata: Mapped[dict[str, Any]] = mapped_column(
        JSON,
        nullable=False,
        default=dict
    )


    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False
    )
