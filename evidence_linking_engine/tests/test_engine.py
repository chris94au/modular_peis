import pytest
from datetime import datetime, timezone
from uuid import uuid4
from peis_core.models import Claim, ClaimType, ClaimStatus, Document, Source, SourceType, EvidenceRelation, EvidenceType
from evidence_linking_engine import ClaimEvidenceMatcher, EvidenceLinkingError

def get_now():
    return datetime.now(timezone.utc)

def test_claim_and_document_produces_evidence():
    now = get_now()
    claim = Claim(
        id=uuid4(),
        created_at=now,
        updated_at=now,
        statement="Inflation rates are rising across Europe significantly",
        claim_type=ClaimType.STATISTICAL,
        status=ClaimStatus.UNVERIFIED,
        extraction_confidence=0.9
    )
    doc = Document(
        id=uuid4(),
        created_at=now,
        updated_at=now,
        title="Inflation rates rising across Europe",
        content="Inflation rates are rising across Europe significantly according to recent data.",
        language="de",
        reliability_score=0.85
    )
    matcher = ClaimEvidenceMatcher(min_similarity=0.1)
    graph = matcher.link([claim], [doc])

    assert len(graph.evidence) == 1
    assert len(graph.edges) == 1
    assert graph.evidence[0].evidence_strength == 0.85
    assert graph.edges[0].claim_id == claim.id
    assert graph.edges[0].document_id == doc.id

def test_semantic_neutral_relation_and_unchanged_status():
    """Test 1: Relation bleibt neutral (RELATED) und ClaimStatus bleibt UNVERIFIED."""
    now = get_now()
    claim = Claim(
        id=uuid4(),
        created_at=now,
        updated_at=now,
        statement="Renewable energy investments hit record highs",
        claim_type=ClaimType.STATISTICAL,
        status=ClaimStatus.UNVERIFIED,
        extraction_confidence=0.9
    )
    doc = Document(
        id=uuid4(),
        created_at=now,
        updated_at=now,
        title="Renewable energy investments hit record highs",
        content="Renewable energy investments hit record highs globally this year.",
        language="en"
    )
    matcher = ClaimEvidenceMatcher(min_similarity=0.1)
    graph = matcher.link([claim], [doc])

    assert len(graph.evidence) == 1
    assert graph.evidence[0].relation == EvidenceRelation.RELATED
    assert graph.claims[0].status == ClaimStatus.UNVERIFIED

def test_government_source_mapping():
    """Test 2: Government Source mappt korrekt auf PRIMARY_SOURCE."""
    now = get_now()
    source = Source(
        id=uuid4(),
        created_at=now,
        updated_at=now,
        name="Federal Statistical Office",
        url="https://destatis.de",
        source_type=SourceType.GOVERNMENT
    )
    doc = Document(
        id=uuid4(),
        created_at=now,
        updated_at=now,
        source_id=source.id,
        title="National Census Data",
        content="Official census figures for the past fiscal year.",
        language="de"
    )
    claim = Claim(
        id=uuid4(),
        created_at=now,
        updated_at=now,
        statement="National census figures published",
        claim_type=ClaimType.STATISTICAL,
        status=ClaimStatus.UNVERIFIED,
        extraction_confidence=0.95
    )
    matcher = ClaimEvidenceMatcher(min_similarity=0.1)
    graph = matcher.link([claim], [doc], sources=[source])

    assert len(graph.evidence) == 1
    assert graph.evidence[0].evidence_type == EvidenceType.PRIMARY_SOURCE

def test_evidence_edge_correctly_structured():
    now = get_now()
    claim = Claim(
        id=uuid4(),
        created_at=now,
        updated_at=now,
        statement="Economic growth slowed down in Q3",
        claim_type=ClaimType.STATISTICAL,
        status=ClaimStatus.UNVERIFIED,
        extraction_confidence=0.8
    )
    doc = Document(
        id=uuid4(),
        created_at=now,
        updated_at=now,
        title="Economic growth slowed down in Q3",
        content="Economic growth slowed down in Q3 across all major sectors.",
        language="en"
    )
    matcher = ClaimEvidenceMatcher(min_similarity=0.1)
    graph = matcher.link([claim], [doc])

    edge = graph.edges[0]
    assert edge.claim_id == claim.id
    assert edge.document_id == doc.id
    assert edge.evidence_id == graph.evidence[0].id

def test_empty_claim_list_raises_error():
    now = get_now()
    doc = Document(
        id=uuid4(),
        created_at=now,
        updated_at=now,
        title="Test Doc",
        content="Test content",
        language="de"
    )
    matcher = ClaimEvidenceMatcher()
    with pytest.raises(EvidenceLinkingError):
        matcher.link([], [doc])

def test_low_similarity_produces_no_evidence():
    now = get_now()
    claim = Claim(
        id=uuid4(),
        created_at=now,
        updated_at=now,
        statement="Quantum computing breakthrough achieved",
        claim_type=ClaimType.FACTUAL,
        status=ClaimStatus.UNVERIFIED,
        extraction_confidence=0.8
    )
    doc = Document(
        id=uuid4(),
        created_at=now,
        updated_at=now,
        title="Recipe for chocolate cake",
        content="Mix flour, sugar, and cocoa powder to bake a delicious cake.",
        language="en"
    )
    matcher = ClaimEvidenceMatcher(min_similarity=0.5)
    graph = matcher.link([claim], [doc])

    assert len(graph.evidence) == 0
    assert len(graph.edges) == 0

def test_input_objects_not_mutated():
    now = get_now()
    claim = Claim(
        id=uuid4(),
        created_at=now,
        updated_at=now,
        statement="Renewable energy investments hit record highs",
        claim_type=ClaimType.STATISTICAL,
        status=ClaimStatus.UNVERIFIED,
        extraction_confidence=0.9
    )
    doc = Document(
        id=uuid4(),
        created_at=now,
        updated_at=now,
        title="Renewable energy investments hit record highs",
        content="Renewable energy investments hit record highs globally this year.",
        language="en"
    )
    claim_dump = claim.model_dump()
    doc_dump = doc.model_dump()

    matcher = ClaimEvidenceMatcher(min_similarity=0.1)
    matcher.link([claim], [doc])

    assert claim.model_dump() == claim_dump
    assert doc.model_dump() == doc_dump

def test_invalid_similarity_threshold():
    with pytest.raises(EvidenceLinkingError):
        ClaimEvidenceMatcher(min_similarity=1.5)
