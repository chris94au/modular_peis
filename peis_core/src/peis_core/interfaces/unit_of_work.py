from abc import ABC, abstractmethod
from typing import ContextManager

class IUnitOfWork(ABC):
    """
    Abstract Unit of Work interface defining database transaction boundaries.
    Must be implemented by concrete storage adapters.
    """

    @abstractmethod
    def transaction(self) -> ContextManager:
        """
        Context manager for multi-operation database transactions.
        Guarantees commit on clean exit and rollback on failure.
        """
        pass
