from datetime import datetime, timezone
from typing import List, Optional, Dict, Any
from uuid import UUID, uuid4
from pydantic import BaseModel, Field

class Source(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    url: Optional[str] = None
    title: Optional[str] = None
    author: Optional[str] = None
    publisher: Optional[str] = None
    publish_date: Optional[datetime] = None
    source_type: Optional[str] = None
    reliability_score: Optional[float] = None
    metadata: Dict[str, Any] = Field(default_factory=dict)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class Document(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    source_id: Optional[UUID] = None
    title: Optional[str] = None
    content: Optional[str] = None
    url: Optional[str] = None
    publication_date: Optional[datetime] = None
    author: Optional[str] = None
    topics: List[str] = Field(default_factory=list)
    metadata: Dict[str, Any] = Field(default_factory=dict)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class Evidence(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    claim_id: Optional[UUID] = None
    source_id: Optional[UUID] = None
    document_id: Optional[UUID] = None
    text: Optional[str] = None
    relevance_score: Optional[float] = None
    supports: Optional[bool] = None
    metadata: Dict[str, Any] = Field(default_factory=dict)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class Claim(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    document_id: Optional[UUID] = None
    statement: Optional[str] = None
    context: Optional[str] = None
    confidence: Optional[float] = None
    category: Optional[str] = None
    metadata: Dict[str, Any] = Field(default_factory=dict)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    evidences: List[Evidence] = Field(default_factory=list)

class EvaluationItem(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    evaluation_id: Optional[UUID] = None
    criterion: str
    score: float
    reasoning: Optional[str] = None

class EvaluationResult(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    source_id: Optional[UUID] = None
    overall_score: Optional[float] = None
    verdict: Optional[str] = None
    summary: Optional[str] = None
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    items: List[EvaluationItem] = Field(default_factory=list)

class ReportSection(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    report_id: Optional[UUID] = None
    title: str
    content: str
    order: int = 0
    section_type: Optional[str] = None

class Report(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    title: str
    summary: Optional[str] = None
    metadata: Dict[str, Any] = Field(default_factory=dict)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    sections: List[ReportSection] = Field(default_factory=list)
