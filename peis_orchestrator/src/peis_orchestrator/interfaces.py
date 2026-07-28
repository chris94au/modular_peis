from typing import List, Protocol, runtime_checkable


@runtime_checkable
class ResearchProviderProtocol(Protocol):
    def search(self, query: str, max_results: int) -> List[dict]:
        ...


@runtime_checkable
class IngestionProviderProtocol(Protocol):
    def process_document(self, raw_content: str, metadata: dict) -> dict:
        ...


@runtime_checkable
class StorageProviderProtocol(Protocol):
    def save_source(self, source: dict) -> str:
        ...

    def save_document(self, document: dict) -> str:
        ...

    def save_claim(self, claim: dict) -> str:
        ...

    def save_evidence(self, evidence: dict) -> str:
        ...


@runtime_checkable
class AnalysisProviderProtocol(Protocol):
    def analyze_document(self, document_id: str, content: str) -> dict:
        ...


@runtime_checkable
class EvaluationProviderProtocol(Protocol):
    def evaluate_claims(self, claim_ids: List[str]) -> dict:
        ...


@runtime_checkable
class ReportProviderProtocol(Protocol):
    def generate_report(self, query_id: str, analysis_results: dict, evaluations: dict) -> dict:
        ...
