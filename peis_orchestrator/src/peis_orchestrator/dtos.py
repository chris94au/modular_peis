from datetime import datetime, timezone
from typing import Any, Dict, Optional
from pydantic import BaseModel, Field


class WorkflowRequest(BaseModel):
    query_id: str
    query_statement: str
    max_results: int = Field(default=10, ge=1, le=100)
    metadata: Dict[str, Any] = Field(default_factory=dict)


class WorkflowResult(BaseModel):
    query_id: str
    status: str  # "SUCCESS" or "FAILED"
    sources_count: int = 0
    documents_count: int = 0
    claims_count: int = 0
    evidence_count: int = 0
    evaluations_count: int = 0
    report_id: Optional[str] = None
    report_summary: Optional[str] = None
    error_message: Optional[str] = None
    executed_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
