from typing import List

from sqlalchemy import create_engine, select
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.pool import StaticPool

from peis_core.models import Document, EntityID
from peis_core.exceptions import ResourceNotFoundError

from storage_engine.src.storage_engine.ports.storage_provider import StorageProvider
from storage_engine.src.storage_engine.adapters.sqlalchemy.orm_models import (
    DocumentORM
)


class SQLiteStorageProvider(StorageProvider[Document]):

    def __init__(
        self,
        connection_string: str = "sqlite:///peis_storage.db",
        use_static_pool: bool = False
    ):

        connect_args = {}

        if connection_string.startswith("sqlite"):
            connect_args["check_same_thread"] = False


        kwargs = {
            "echo": False,
            "connect_args": connect_args
        }


        if use_static_pool or connection_string == "sqlite:///:memory:":
            kwargs["poolclass"] = StaticPool


        self.engine = create_engine(
            connection_string,
            **kwargs
        )

        self.SessionLocal = sessionmaker(
            bind=self.engine
        )


    def _to_domain(
        self,
        orm: DocumentORM
    ) -> Document:

        return Document(
            id=orm.id,
            created_at=orm.created_at,
            updated_at=orm.updated_at,

            title=orm.title,
            content=orm.content,

            source_id=orm.source_id,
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
            topics=orm.topics or [],

            metadata=orm.metadata or {}
        )


    def save(
        self,
        entity: Document
    ) -> None:

        with self.SessionLocal() as session:

            orm = session.get(
                DocumentORM,
                entity.id
            )


            if orm:

                for field, value in entity.model_dump().items():

                    if hasattr(orm, field):

                        setattr(
                            orm,
                            field,
                            value
                        )

            else:

                orm = DocumentORM(
                    **entity.model_dump()
                )

                session.add(orm)


            session.commit()


    def load(
        self,
        id: EntityID
    ) -> Document:

        with self.SessionLocal() as session:

            orm = session.get(
                DocumentORM,
                id
            )

            if not orm:
                raise ResourceNotFoundError(id)


            return self._to_domain(orm)



    def delete(
        self,
        id: EntityID
    ) -> None:

        with self.SessionLocal() as session:

            orm = session.get(
                DocumentORM,
                id
            )


            if not orm:
                raise ResourceNotFoundError(id)


            session.delete(orm)

            session.commit()



    def search_documents(
        self,
        query: str,
        limit: int = 10
    ) -> List[Document]:

        with self.SessionLocal() as session:

            stmt = (
                select(DocumentORM)
                .where(
                    DocumentORM.title.ilike(
                        f"%{query}%"
                    )
                    |
                    DocumentORM.content.ilike(
                        f"%{query}%"
                    )
                )
                .limit(limit)
            )


            docs = session.execute(stmt).scalars().all()


            return [
                self._to_domain(doc)
                for doc in docs
            ]
