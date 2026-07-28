import contextvars
import logging
from typing import List, Optional, Tuple
from contextlib import contextmanager
from uuid import UUID
from sqlalchemy import create_engine, select, event
from sqlalchemy.orm import sessionmaker, Session, joinedload

from peis_core.models.domain import (
    Source,
    Document,
    Claim,
    Evidence,
    EvaluationResult,
    Report,
)
from peis_core.interfaces.storage import StorageProviderInterface
from storage_engine.adapters.sqlalchemy.orm_models import (
    Base,
    SourceORM,
    DocumentORM,
    ClaimORM,
    EvidenceORM,
    EvaluationResultORM,
    ReportORM,
)
from storage_engine.adapters.sqlalchemy.mappers import DomainMapper
from storage_engine.domain.unit_of_work import SQLAlchemyUnitOfWork

logger = logging.getLogger(__name__)

_current_session: contextvars.ContextVar[Optional[Session]] = contextvars.ContextVar(
    "_current_session", default=None
)

class SQLiteStorageProvider(StorageProviderInterface):
    """
    Relational SQLite Persistence Layer fully implementing StorageProviderInterface.
    Operates strictly on Pydantic Domain entities and enforces SQLite Foreign Key constraints.
    """

    def __init__(self, connection_string: str = "sqlite:///peis_storage.db"):
        self.connection_string = connection_string

        connect_args = {}
        if connection_string.startswith("sqlite"):
            connect_args["check_same_thread"] = False

        self.engine = create_engine(connection_string, connect_args=connect_args)

        # Enforce SQLite Foreign Key constraints
        if connection_string.startswith("sqlite"):
            @event.listens_for(self.engine, "connect")
            def set_sqlite_pragma(dbapi_connection, connection_record):
                cursor = dbapi_connection.cursor()
                cursor.execute("PRAGMA foreign_keys=ON")
                cursor.close()

        self.SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=self.engine)
        self.uow = SQLAlchemyUnitOfWork(self.SessionLocal)

        Base.metadata.create_all(bind=self.engine)

    @contextmanager
    def transaction(self):
        """
        Implements IUnitOfWork.transaction boundary.
        """
        existing_session = _current_session.get()
        if existing_session is not None:
            yield existing_session
            return

        session = self.SessionLocal()
        token = _current_session.set(session)
        try:
            yield session
            session.commit()
            logger.debug("Transaction committed successfully.")
        except Exception as e:
            session.rollback()
            logger.error(f"Transaction failed and rolled back: {e}")
            raise e
        finally:
            _current_session.reset(token)
            session.close()

    def _get_active_session(self) -> Tuple[Session, bool]:
        """Returns tuple of (session, is_transaction_managed)."""
        session = _current_session.get()
        if session is not None:
            return session, True
        return self.SessionLocal(), False

    # --- SOURCES ---
    def save_sources(self, sources: List[Source]) -> None:
        session, is_managed = self._get_active_session()
        try:
            for src in sources:
                orm_obj = DomainMapper.source_to_orm(src)
                session.merge(orm_obj)
            if not is_managed:
                session.commit()
        except Exception as e:
            if not is_managed:
                session.rollback()
            logger.error(f"Failed to save sources: {e}")
            raise e
        finally:
            if not is_managed:
                session.close()

    def save_source(self, source: Source) -> None:
        self.save_sources([source])

    def get_source(self, source_id: UUID) -> Optional[Source]:
        str_id = str(source_id)
        session, is_managed = self._get_active_session()
        try:
            stmt = select(SourceORM).where(SourceORM.id == str_id)
            res = session.execute(stmt).scalar_one_or_none()
            return DomainMapper.orm_to_source(res) if res else None
        finally:
            if not is_managed:
                session.close()

    # --- DOCUMENTS ---
    def save_documents(self, documents: List[Document]) -> None:
        session, is_managed = self._get_active_session()
        try:
            for doc in documents:
                orm_obj = DomainMapper.document_to_orm(doc)
                session.merge(orm_obj)
            if not is_managed:
                session.commit()
        except Exception as e:
            if not is_managed:
                session.rollback()
            logger.error(f"Failed to save documents: {e}")
            raise e
        finally:
            if not is_managed:
                session.close()

    def save_document(self, document: Document) -> None:
        self.save_documents([document])

    def get_document(self, document_id: UUID) -> Optional[Document]:
        str_id = str(document_id)
        session, is_managed = self._get_active_session()
        try:
            stmt = select(DocumentORM).where(DocumentORM.id == str_id)
            res = session.execute(stmt).scalar_one_or_none()
            return DomainMapper.orm_to_document(res) if res else None
        finally:
            if not is_managed:
                session.close()

    def get_documents(self) -> List[Document]:
        session, is_managed = self._get_active_session()
        try:
            stmt = select(DocumentORM)
            res = session.execute(stmt).scalars().all()
            return [DomainMapper.orm_to_document(doc) for doc in res]
        finally:
            if not is_managed:
                session.close()

    def delete_document(self, document_id: UUID) -> bool:
        str_id = str(document_id)
        session, is_managed = self._get_active_session()
        try:
            stmt = select(DocumentORM).where(DocumentORM.id == str_id)
            doc = session.execute(stmt).scalar_one_or_none()
            if doc:
                session.delete(doc)
                if not is_managed:
                    session.commit()
                return True
            return False
        except Exception as e:
            if not is_managed:
                session.rollback()
            logger.error(f"Failed to delete document {document_id}: {e}")
            raise e
        finally:
            if not is_managed:
                session.close()

    def search_documents(self, query: str) -> List[Document]:
        session, is_managed = self._get_active_session()
        try:
            stmt = select(DocumentORM).where(
                (DocumentORM.title.ilike(f"%{query}%")) | (DocumentORM.content.ilike(f"%{query}%"))
            )
            res = session.execute(stmt).scalars().all()
            return [DomainMapper.orm_to_document(doc) for doc in res]
        finally:
            if not is_managed:
                session.close()

    # --- CLAIMS ---
    def save_claims(self, claims: List[Claim]) -> None:
        session, is_managed = self._get_active_session()
        try:
            for clm in claims:
                orm_obj = DomainMapper.claim_to_orm(clm)
                session.merge(orm_obj)
            if not is_managed:
                session.commit()
        except Exception as e:
            if not is_managed:
                session.rollback()
            logger.error(f"Failed to save claims: {e}")
            raise e
        finally:
            if not is_managed:
                session.close()

    def save_claim(self, claim: Claim) -> None:
        self.save_claims([claim])

    def get_claim(self, claim_id: UUID) -> Optional[Claim]:
        str_id = str(claim_id)
        session, is_managed = self._get_active_session()
        try:
            stmt = (
                select(ClaimORM)
                .options(joinedload(ClaimORM.evidences))
                .where(ClaimORM.id == str_id)
            )
            res = session.execute(stmt).unique().scalar_one_or_none()
            return DomainMapper.orm_to_claim(res) if res else None
        finally:
            if not is_managed:
                session.close()

    def get_claims(self, document_id: Optional[UUID] = None) -> List[Claim]:
        session, is_managed = self._get_active_session()
        try:
            stmt = select(ClaimORM).options(joinedload(ClaimORM.evidences))
            if document_id:
                stmt = stmt.where(ClaimORM.document_id == str(document_id))
            res = session.execute(stmt).unique().scalars().all()
            return [DomainMapper.orm_to_claim(clm) for clm in res]
        finally:
            if not is_managed:
                session.close()

    # --- EVIDENCE ---
    def save_evidence(self, evidences: List[Evidence]) -> None:
        session, is_managed = self._get_active_session()
        try:
            for ev in evidences:
                orm_obj = DomainMapper.evidence_to_orm(ev)
                session.merge(orm_obj)
            if not is_managed:
                session.commit()
        except Exception as e:
            if not is_managed:
                session.rollback()
            logger.error(f"Failed to save evidence: {e}")
            raise e
        finally:
            if not is_managed:
                session.close()

    def get_evidence(self, evidence_id: UUID) -> Optional[Evidence]:
        str_id = str(evidence_id)
        session, is_managed = self._get_active_session()
        try:
            stmt = select(EvidenceORM).where(EvidenceORM.id == str_id)
            res = session.execute(stmt).scalar_one_or_none()
            return DomainMapper.orm_to_evidence(res) if res else None
        finally:
            if not is_managed:
                session.close()

    def get_evidences(self, claim_id: Optional[UUID] = None) -> List[Evidence]:
        session, is_managed = self._get_active_session()
        try:
            stmt = select(EvidenceORM)
            if claim_id:
                stmt = stmt.where(EvidenceORM.claim_id == str(claim_id))
            res = session.execute(stmt).scalars().all()
            return [DomainMapper.orm_to_evidence(ev) for ev in res]
        finally:
            if not is_managed:
                session.close()

    # --- EVALUATIONS ---
    def save_evaluation(self, evaluation: EvaluationResult) -> None:
        session, is_managed = self._get_active_session()
        try:
            orm_obj = DomainMapper.evaluation_to_orm(evaluation)
            session.merge(orm_obj)
            if not is_managed:
                session.commit()
        except Exception as e:
            if not is_managed:
                session.rollback()
            logger.error(f"Failed to save evaluation: {e}")
            raise e
        finally:
            if not is_managed:
                session.close()

    def get_evaluation(self, evaluation_id: UUID) -> Optional[EvaluationResult]:
        str_id = str(evaluation_id)
        session, is_managed = self._get_active_session()
        try:
            stmt = (
                select(EvaluationResultORM)
                .options(joinedload(EvaluationResultORM.items))
                .where(EvaluationResultORM.id == str_id)
            )
            res = session.execute(stmt).unique().scalar_one_or_none()
            return DomainMapper.orm_to_evaluation(res) if res else None
        finally:
            if not is_managed:
                session.close()

    # --- REPORTS ---
    def save_report(self, report: Report) -> None:
        session, is_managed = self._get_active_session()
        try:
            orm_obj = DomainMapper.report_to_orm(report)
            session.merge(orm_obj)
            if not is_managed:
                session.commit()
        except Exception as e:
            if not is_managed:
                session.rollback()
            logger.error(f"Failed to save report: {e}")
            raise e
        finally:
            if not is_managed:
                session.close()

    def get_report(self, report_id: UUID) -> Optional[Report]:
        str_id = str(report_id)
        session, is_managed = self._get_active_session()
        try:
            stmt = (
                select(ReportORM)
                .options(joinedload(ReportORM.sections))
                .where(ReportORM.id == str_id)
            )
            res = session.execute(stmt).unique().scalar_one_or_none()
            return DomainMapper.orm_to_report(res) if res else None
        finally:
            if not is_managed:
                session.close()
