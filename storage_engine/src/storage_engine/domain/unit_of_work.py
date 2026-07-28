import logging
from contextlib import contextmanager
from typing import Generator
from sqlalchemy.orm import Session, sessionmaker
from peis_core.interfaces.unit_of_work import IUnitOfWork

logger = logging.getLogger(__name__)

class SQLAlchemyUnitOfWork(IUnitOfWork):
    """
    SQLAlchemy implementation of the IUnitOfWork interface.
    Manages session lifecycle and transaction boundaries.
    """

    def __init__(self, session_factory: sessionmaker):
        self.session_factory = session_factory

    @contextmanager
    def transaction(self) -> Generator[Session, None, None]:
        session: Session = self.session_factory()
        try:
            yield session
            session.commit()
            logger.debug("Transaction committed successfully.")
        except Exception as e:
            session.rollback()
            logger.error(f"Transaction aborted and rolled back due to error: {e}")
            raise e
        finally:
            session.close()
