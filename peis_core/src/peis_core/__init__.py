"""
PEIS Core Contracts.

Fundamentale Domain-Schicht des Personal Epistemic Information System.

Dieses Paket enthält ausschließlich:
- Domain Models
- Value Types
- Enumerations
- Interface Contracts
- Domain Exceptions

Es kennt keine Infrastruktur:
- keine Datenbanken
- keine APIs
- kein Crawling
- keine KI/LLM-Komponenten
- keine UI-Komponenten

Dependency Rule:
Alle externen Module dürfen peis_core importieren.
peis_core importiert niemals externe PEIS-Module.
"""

from .models import (
    EntityID,
    EntityModel,
    Document,
    Source,
    SourceType,
    Claim,
    ClaimType,
    ClaimStatus,
    Evidence,
    EvidenceType,
    EvidenceRelation,
    SearchRequest,
    SearchResult,
    SourceEvaluation,
    ResearchReport,
)

from .interfaces import (
    DocumentProvider,
    SearchProvider,
    AnalysisProvider,
    StorageProvider,
    EvaluationProvider,
)

from .exceptions import (
    PEISError,
    ProviderError,
    ResourceNotFoundError,
)


__all__ = [
    # Common
    "EntityID",
    "EntityModel",

    # Domain Models
    "Document",
    "Source",
    "SourceType",
    "Claim",
    "ClaimType",
    "ClaimStatus",
    "Evidence",
    "EvidenceType",
    "EvidenceRelation",
    "SearchRequest",
    "SearchResult",
    "SourceEvaluation",
    "ResearchReport",

    # Interfaces
    "DocumentProvider",
    "SearchProvider",
    "AnalysisProvider",
    "StorageProvider",
    "EvaluationProvider",

    # Exceptions
    "PEISError",
    "ProviderError",
    "ResourceNotFoundError",
]
