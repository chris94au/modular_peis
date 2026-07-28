import pytest
from unittest.mock import MagicMock
from peis_orchestrator import EpistemicOrchestrator, WorkflowRequest


@pytest.fixture
def mock_providers():
    research = MagicMock()
    research.search.return_value = [
        {
            "source_id": "src-1",
            "source_name": "Knowledge Source",
            "url": "https://example.com/epistemics",
            "source_type": "web",
            "content": "Epistemic systems coordinate reliable information.",
        }
    ]

    ingestion = MagicMock()
    ingestion.process_document.return_value = {
        "id": "doc-1",
        "title": "Epistemics Overview",
        "content": "Cleaned and processed content.",
        "language": "en",
        "metadata": {},
    }

    storage = MagicMock()
    storage.save_source.return_value = "src-1"
    storage.save_document.return_value = "doc-1"
    storage.save_claim.return_value = "claim-1"
    storage.save_evidence.return_value = "ev-1"

    analysis = MagicMock()
    analysis.analyze_document.return_value = {
        "claims": [
            {
                "id": "claim-1",
                "statement": "Epistemic systems are reliable.",
                "claim_type": "factual",
                "confidence": 0.92,
            }
        ],
        "evidence": [
            {
                "id": "ev-1",
                "claim_id": "claim-1",
                "evidence_type": "document",
                "reference": "doc-1",
                "strength": 0.88,
            }
        ],
    }

    evaluation = MagicMock()
    evaluation.evaluate_claims.return_value = {
        "evaluations": [{"claim_id": "claim-1", "score": 0.95}]
    }

    report = MagicMock()
    report.generate_report.return_value = {
        "id": "rep-1",
        "summary": "Report synthesized successfully.",
    }

    return {
        "research": research,
        "ingestion": ingestion,
        "storage": storage,
        "analysis": analysis,
        "evaluation": evaluation,
        "report": report,
    }


def test_successful_workflow(mock_providers):
    orchestrator = EpistemicOrchestrator(
        research_provider=mock_providers["research"],
        ingestion_provider=mock_providers["ingestion"],
        storage_provider=mock_providers["storage"],
        analysis_provider=mock_providers["analysis"],
        evaluation_provider=mock_providers["evaluation"],
        report_provider=mock_providers["report"],
    )

    request = WorkflowRequest(
        query_id="q-001",
        query_statement="How do epistemic systems work?",
        max_results=3,
    )

    result = orchestrator.execute_workflow(request)

    assert result.status == "SUCCESS"
    assert result.query_id == "q-001"
    assert result.sources_count == 1
    assert result.documents_count == 1
    assert result.claims_count == 1
    assert result.evidence_count == 1
    assert result.evaluations_count == 1
    assert result.report_id == "rep-1"
    assert result.report_summary == "Report synthesized successfully."


def test_workflow_step_failure(mock_providers):
    mock_providers["research"].search.side_effect = Exception("Network timeout")

    orchestrator = EpistemicOrchestrator(
        research_provider=mock_providers["research"],
        ingestion_provider=mock_providers["ingestion"],
        storage_provider=mock_providers["storage"],
        analysis_provider=mock_providers["analysis"],
        evaluation_provider=mock_providers["evaluation"],
        report_provider=mock_providers["report"],
    )

    request = WorkflowRequest(
        query_id="q-002",
        query_statement="Failing research step",
    )

    result = orchestrator.execute_workflow(request)

    assert result.status == "FAILED"
    assert "Research" in result.error_message
    assert "Network timeout" in result.error_message
