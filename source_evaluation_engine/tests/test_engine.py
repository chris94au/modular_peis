import pytest
from datetime import datetime, timezone
from uuid import uuid4

from peis_core.models import Source, SourceType, Document, SourceEvaluation
from source_evaluation_engine import SourceEvaluationEngine, InvalidInputError


def get_now():
    return datetime.now(timezone.utc)


def test_engine_evaluation_valid():
    engine = SourceEvaluationEngine()
    now = get_now()

    source = Source(
        id=uuid4(),
        created_at=now,
        updated_at=now,
        name="Test Journal",
        url="https://test.org",
        source_type=SourceType.SCIENTIFIC_JOURNAL,
        description="A peer-reviewed academic journal covering science and technology."
    )

    document = Document(
        id=uuid4(),
        created_at=now,
        updated_at=now,
        title="Empirical Analysis of Market Trends",
        content="This study examines data from 2020 to 2025. Methodology: statistical regression analysis was applied to evaluate market growth by 15 percent.",
        source_id=source.id,
        author="Dr. Alice Smith",
        publisher="Research Press",
        publication_date=now,
        language="en"
    )

    evaluation = engine.evaluate_document(source, document)

    assert isinstance(evaluation, SourceEvaluation)
    assert evaluation.source_id == source.id
    assert evaluation.overall_score > 0.7
    assert evaluation.transparency_score > 0.8
    assert evaluation.methodology_score > 0.7
    assert evaluation.rhetorical_quality_score > 0.7
    assert evaluation.evaluation_method == "rule_based_v1"
    assert len(evaluation.notes) > 0


def test_engine_evaluation_sensationalist_content():
    engine = SourceEvaluationEngine()
    now = get_now()

    source = Source(
        id=uuid4(),
        created_at=now,
        updated_at=now,
        name="Blog X",
        url="https://blog.com",
        source_type=SourceType.BLOG,
        description="Personal opinion blog."
    )

    document = Document(
        id=uuid4(),
        created_at=now,
        updated_at=now,
        title="SHOCKING DISASTER!",
        content="This is an unbelievable scandal and a total disaster!! Everyone must know the hoax!!",
        language="en"
    )

    evaluation = engine.evaluate_document(source, document)

    assert evaluation.rhetorical_quality_score < 0.6
    assert evaluation.overall_score < 0.7


def test_engine_evaluate_interface_method():
    engine = SourceEvaluationEngine()
    now = get_now()

    source = Source(
        id=uuid4(),
        created_at=now,
        updated_at=now,
        name="Gov Source",
        url="https://gov.org",
        source_type=SourceType.GOVERNMENT,
        description="Official government portal."
    )

    evaluation = engine.evaluate(source)
    assert isinstance(evaluation, SourceEvaluation)
    assert evaluation.source_id == source.id


def test_invalid_input_raises_error():
    engine = SourceEvaluationEngine()
    now = get_now()
    source = Source(
        id=uuid4(),
        created_at=now,
        updated_at=now,
        name="Test",
        url="https://test.com",
        source_type=SourceType.NEWS
    )

    with pytest.raises(InvalidInputError):
        engine.evaluate_document(source, None)  # type: ignore
