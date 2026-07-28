import json
import pytest
from datetime import datetime, timezone
from uuid import uuid4
from pydantic import ValidationError
from peis_core.models.document import Document
from peis_core.models.claim import ClaimType
from peis_core.exceptions import ProviderError
from ai_analysis_engine import AIAnalysisEngine, AIAnalysisProviderError, DocumentTooLargeError, AnalysisDTO
from tests.conftest import MockTestLLMProvider

def test_engine_successful_analysis():
    valid_payload = {
        "summary": "Zusammenfassung des Testdokuments.",
        "claims": [
            {
                "statement": "Die Inflationsrate liegt bei 2.5%",
                "claim_type": "STATISTICAL",
                "extraction_confidence": 0.95
            }
        ],
        "arguments": [
            {
                "premise": "Die Nachfrage steigt.",
                "conclusion": "Preise steigen.",
                "confidence": 0.85
            }
        ]
    }
    mock_llm = MockTestLLMProvider(json.dumps(valid_payload))
    engine = AIAnalysisEngine(llm_provider=mock_llm)

    doc = Document(
        id=uuid4(),
        created_at=datetime.now(timezone.utc),
        updated_at=datetime.now(timezone.utc),
        title="Wirtschaftsbericht",
        content="Die Inflationsrate liegt bei 2.5% und die Nachfrage steigt.",
        language="de"
    )

    claims = engine.analyze(doc)
    assert len(claims) == 1
    assert claims[0].statement == "Die Inflationsrate liegt bei 2.5%"
    assert claims[0].claim_type == ClaimType.STATISTICAL
    assert claims[0].extraction_confidence == 0.95

def test_engine_document_too_large():
    mock_llm = MockTestLLMProvider("{}")
    engine = AIAnalysisEngine(llm_provider=mock_llm, max_document_chars=10)

    doc = Document(
        id=uuid4(),
        created_at=datetime.now(timezone.utc),
        updated_at=datetime.now(timezone.utc),
        title="Zu lang",
        content="Dieser Text ist definitiv zu lang für das Limit.",
        language="de"
    )

    with pytest.raises(DocumentTooLargeError):
        engine.analyze(doc)

def test_engine_invalid_json_raises_provider_error():
    mock_llm = MockTestLLMProvider("Das ist kein JSON")
    engine = AIAnalysisEngine(llm_provider=mock_llm)

    doc = Document(
        id=uuid4(),
        created_at=datetime.now(timezone.utc),
        updated_at=datetime.now(timezone.utc),
        title="Fehler",
        content="Inhalt",
        language="de"
    )

    with pytest.raises(ProviderError):
        engine.analyze(doc)

def test_dto_confidence_bounds_validation():
    with pytest.raises(ValidationError):
        AnalysisDTO(
            summary="Test",
            claims=[
                {
                    "statement": "Aussage",
                    "claim_type": "FACTUAL",
                    "extraction_confidence": 1.5
                }
            ]
        )
