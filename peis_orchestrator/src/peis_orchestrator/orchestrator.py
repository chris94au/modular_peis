import logging
from typing import Any, Dict, List
from uuid import uuid4

from peis_orchestrator.dtos import WorkflowRequest, WorkflowResult
from peis_orchestrator.exceptions import WorkflowStepError
from peis_orchestrator.interfaces import (
    AnalysisProviderProtocol,
    EvaluationProviderProtocol,
    IngestionProviderProtocol,
    ReportProviderProtocol,
    ResearchProviderProtocol,
    StorageProviderProtocol,
)

logger = logging.getLogger("peis_orchestrator")


class EpistemicOrchestrator:
    """Application Service Layer coordinating the PEIS modular pipeline."""

    def __init__(
        self,
        research_provider: ResearchProviderProtocol,
        ingestion_provider: IngestionProviderProtocol,
        storage_provider: StorageProviderProtocol,
        analysis_provider: AnalysisProviderProtocol,
        evaluation_provider: EvaluationProviderProtocol,
        report_provider: ReportProviderProtocol,
    ):
        self.research_provider = research_provider
        self.ingestion_provider = ingestion_provider
        self.storage_provider = storage_provider
        self.analysis_provider = analysis_provider
        self.evaluation_provider = evaluation_provider
        self.report_provider = report_provider

    def execute_workflow(self, request: WorkflowRequest) -> WorkflowResult:
        logger.info(f"Executing workflow for query_id={request.query_id}: '{request.query_statement}'")

        try:
            # 1. Research Step
            try:
                raw_items = self.research_provider.search(
                    query=request.query_statement, max_results=request.max_results
                )
            except Exception as e:
                raise WorkflowStepError("Research", str(e))

            sources_count = 0
            documents_count = 0
            claims_count = 0
            evidence_count = 0
            evaluations_count = 0
            all_claim_ids: List[str] = []
            analysis_accumulated: Dict[str, Any] = {"claims": [], "evidence": []}

            for item in raw_items:
                # 2. Ingestion Step
                try:
                    raw_content = item.get("content", item.get("snippet", ""))
                    meta = item.get("metadata", {})
                    ingested_doc = self.ingestion_provider.process_document(
                        raw_content=raw_content, metadata=meta
                    )
                except Exception as e:
                    raise WorkflowStepError("Ingestion", str(e))

                # 3. Storage Step (Source & Document)
                try:
                    source_id = item.get("source_id", str(uuid4()))
                    source_obj = {
                        "id": source_id,
                        "name": item.get("source_name", "External Source"),
                        "url": item.get("url", ""),
                        "source_type": item.get("source_type", "web"),
                    }
                    self.storage_provider.save_source(source_obj)
                    sources_count += 1

                    doc_id = ingested_doc.get("id", str(uuid4()))
                    doc_obj = {
                        "id": doc_id,
                        "title": ingested_doc.get("title", request.query_statement),
                        "content": ingested_doc.get("content", raw_content),
                        "source_url": item.get("url"),
                        "publication_date": ingested_doc.get("publication_date"),
                        "language": ingested_doc.get("language", "en"),
                        "metadata": ingested_doc.get("metadata", {}),
                    }
                    self.storage_provider.save_document(doc_obj)
                    documents_count += 1
                except Exception as e:
                    raise WorkflowStepError("Storage", str(e))

                # 4. Analysis Step
                try:
                    analysis_res = self.analysis_provider.analyze_document(
                        document_id=doc_id, content=doc_obj["content"]
                    )
                except Exception as e:
                    raise WorkflowStepError("Analysis", str(e))

                extracted_claims = analysis_res.get("claims", [])
                extracted_evidence = analysis_res.get("evidence", [])

                for claim in extracted_claims:
                    try:
                        claim_id = claim.get("id", str(uuid4()))
                        claim_obj = {
                            "id": claim_id,
                            "statement": claim.get("statement", ""),
                            "claim_type": claim.get("claim_type", "factual"),
                            "confidence": claim.get("confidence", 0.5),
                        }
                        self.storage_provider.save_claim(claim_obj)
                        claims_count += 1
                        all_claim_ids.append(claim_id)
                        analysis_accumulated["claims"].append(claim_obj)
                    except Exception as e:
                        raise WorkflowStepError("Storage (Claim)", str(e))

                for ev in extracted_evidence:
                    try:
                        ev_id = ev.get("id", str(uuid4()))
                        ev_obj = {
                            "id": ev_id,
                            "claim_id": ev.get("claim_id", all_claim_ids[-1] if all_claim_ids else str(uuid4())),
                            "evidence_type": ev.get("evidence_type", "document"),
                            "reference": ev.get("reference", doc_id),
                            "strength": ev.get("strength", 0.5),
                        }
                        self.storage_provider.save_evidence(ev_obj)
                        evidence_count += 1
                        analysis_accumulated["evidence"].append(ev_obj)
                    except Exception as e:
                        raise WorkflowStepError("Storage (Evidence)", str(e))

            # 5. Evaluation Step
            evaluation_res = {}
            if all_claim_ids:
                try:
                    evaluation_res = self.evaluation_provider.evaluate_claims(all_claim_ids)
                    evaluations_count = len(evaluation_res.get("evaluations", []))
                except Exception as e:
                    raise WorkflowStepError("Evaluation", str(e))

            # 6. Report Step
            try:
                report_res = self.report_provider.generate_report(
                    query_id=request.query_id,
                    analysis_results=analysis_accumulated,
                    evaluations=evaluation_res,
                )
                report_id = report_res.get("id", str(uuid4()))
                report_summary = report_res.get("summary", "Report generated successfully.")
            except Exception as e:
                raise WorkflowStepError("Report", str(e))

            logger.info(f"Workflow successfully completed for query_id={request.query_id}")
            return WorkflowResult(
                query_id=request.query_id,
                status="SUCCESS",
                sources_count=sources_count,
                documents_count=documents_count,
                claims_count=claims_count,
                evidence_count=evidence_count,
                evaluations_count=evaluations_count,
                report_id=report_id,
                report_summary=report_summary,
            )

        except WorkflowStepError as we:
            logger.error(f"Workflow step error: {we}")
            return WorkflowResult(
                query_id=request.query_id,
                status="FAILED",
                error_message=str(we),
            )
        except Exception as ex:
            logger.error(f"Unexpected workflow error: {ex}")
            return WorkflowResult(
                query_id=request.query_id,
                status="FAILED",
                error_message=f"Unexpected error: {str(ex)}",
            )
