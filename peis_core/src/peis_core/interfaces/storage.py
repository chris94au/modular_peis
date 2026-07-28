from abc import ABC, abstractmethod
from typing import List, Optional
from uuid import UUID

from peis_core.models import (
    Source,
    Document,
    Claim,
    Evidence,
    SourceEvaluation,
    ResearchReport,
)
from peis_core.interfaces.unit_of_work import IUnitOfWork


class StorageProviderInterface(IUnitOfWork, ABC):
    """
    Core contract for persistence providers operating exclusively on canonical Pydantic Domain Entities.
    """

    # --- Sources ---
    @abstractmethod
    def save_sources(self, sources: List[Source]) -> None:
        pass

    @abstractmethod
    def save_source(self, source: Source) -> None:
        pass

    @abstractmethod
    def get_source(self, source_id: UUID) -> Optional[Source]:
        pass

    # --- Documents ---
    @abstractmethod
    def save_documents(self, documents: List[Document]) -> None:
        pass

    @abstractmethod
    def save_document(self, document: Document) -> None:
        pass

    @abstractmethod
    def get_document(self, document_id: UUID) -> Optional[Document]:
        pass

    @abstractmethod
    def get_documents(self) -> List[Document]:
        pass

    @abstractmethod
    def delete_document(self, document_id: UUID) -> bool:
        pass

    @abstractmethod
    def search_documents(self, query: str) -> List[Document]:
        pass

    # --- Claims ---
    @abstractmethod
    def save_claims(self, claims: List[Claim]) -> None:
        pass

    @abstractmethod
    def save_claim(self, claim: Claim) -> None:
        pass

    @abstractmethod
    def get_claim(self, claim_id: UUID) -> Optional[Claim]:
        pass

    @abstractmethod
    def get_claims(self, document_id: Optional[UUID] = None) -> List[Claim]:
        pass

    # --- Evidence ---
    @abstractmethod
    def save_evidence(self, evidences: List[Evidence]) -> None:
        pass

    @abstractmethod
    def get_evidence(self, evidence_id: UUID) -> Optional[Evidence]:
        pass

    @abstractmethod
    def get_evidences(self, claim_id: Optional[UUID] = None) -> List[Evidence]:
        pass

    # --- Evaluations ---
    @abstractmethod
    def save_evaluation(self, evaluation: SourceEvaluation) -> None:
        pass

    @abstractmethod
    def get_evaluation(self, evaluation_id: UUID) -> Optional[SourceEvaluation]:
        pass

    # --- Reports ---
    @abstractmethod
    def save_report(self, report: ResearchReport) -> None:
        pass

    @abstractmethod
    def get_report(self, report_id: UUID) -> Optional[ResearchReport]:
        pass