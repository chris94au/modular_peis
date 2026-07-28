import pytest
from datetime import datetime, timezone
from uuid import uuid4

from peis_core.models import (
    Document,
    Claim,
    ClaimType,
    ClaimStatus,
    Evidence,
    EvidenceType,
    EvidenceRelation,
)

from knowledge_graph_engine.engine import NetworkXKnowledgeGraphEngine
from knowledge_graph_engine.dto.query_dto import GraphQueryRequest
from knowledge_graph_engine.exceptions import (
    NodeNotFoundError,
    InvalidGraphOperationError,
)


def get_now():
    return datetime.now(timezone.utc)


def test_add_node_and_query():
    engine = NetworkXKnowledgeGraphEngine()

    doc_id = uuid4()
    doc = Document(
        id=doc_id,
        created_at=get_now(),
        updated_at=get_now(),
        title="Epistemology Overview",
        content="Content text...",
        language="en",
    )

    engine.add_node(doc)

    result = engine.query_graph(GraphQueryRequest(node_id=doc_id))

    assert len(result.nodes) == 1

    node = result.nodes[0]

    assert node["id"] == str(doc_id)
    assert node["title"] == "Epistemology Overview"
    assert node["node_type"] == "Document"


def test_add_arbitrary_relation_and_filtering():
    engine = NetworkXKnowledgeGraphEngine()

    c_id = uuid4()
    e_id = uuid4()

    claim = Claim(
        id=c_id,
        created_at=get_now(),
        updated_at=get_now(),
        statement="Knowledge is justified true belief",
        claim_type=ClaimType.FACTUAL,
        status=ClaimStatus.UNVERIFIED,
        extraction_confidence=0.95,
    )

    evidence = Evidence(
        id=e_id,
        created_at=get_now(),
        updated_at=get_now(),
        claim_id=c_id,
        evidence_type=EvidenceType.SCIENTIFIC_PAPER,
        relation=EvidenceRelation.RELATED,
        reference="Plato's Theaetetus",
        evidence_strength=0.9,
    )

    engine.add_node(claim)
    engine.add_node(evidence)

    engine.add_relation(
        e_id,
        c_id,
        "references",
        attributes={
            "source_engine": "evidence_linking_engine"
        },
    )

    result = engine.query_graph(
        GraphQueryRequest(
            node_id=e_id,
            depth=1,
            relation_type="references",
        )
    )

    assert len(result.nodes) == 2
    assert len(result.edges) == 1

    edge = result.edges[0]

    assert edge["relation_type"] == "references"
    assert edge["source_engine"] == "evidence_linking_engine"


def test_invalid_relation_type_raises_error():
    engine = NetworkXKnowledgeGraphEngine()

    id1, id2 = uuid4(), uuid4()

    doc1 = Document(
        id=id1,
        created_at=get_now(),
        updated_at=get_now(),
        title="A",
        content="A",
        language="en",
    )

    doc2 = Document(
        id=id2,
        created_at=get_now(),
        updated_at=get_now(),
        title="B",
        content="B",
        language="en",
    )

    engine.add_node(doc1)
    engine.add_node(doc2)

    with pytest.raises(InvalidGraphOperationError):
        engine.add_relation(id1, id2, "")

    with pytest.raises(InvalidGraphOperationError):
        engine.add_relation(id1, id2, "   ")


def test_node_not_found_raises_error():
    engine = NetworkXKnowledgeGraphEngine()

    with pytest.raises(NodeNotFoundError):
        engine.add_relation(uuid4(), uuid4(), "references")

    with pytest.raises(NodeNotFoundError):
        engine.query_graph(GraphQueryRequest(node_id=uuid4()))


def test_semantic_hardening_epistemic_neutrality():
    """
    Prüft:
    - Keine automatische Relationserzeugung
    - Keine Mutation der Entity-Daten
    - Keine epistemische Interpretation durch die Graph Engine
    """

    engine = NetworkXKnowledgeGraphEngine()

    claim_id = uuid4()
    doc_id = uuid4()

    claim = Claim(
        id=claim_id,
        created_at=get_now(),
        updated_at=get_now(),
        statement="Unverified assertion",
        claim_type=ClaimType.PREDICTION,
        status=ClaimStatus.UNVERIFIED,
        extraction_confidence=0.5,
    )

    doc = Document(
        id=doc_id,
        created_at=get_now(),
        updated_at=get_now(),
        title="Source Doc",
        content="Text",
        language="en",
    )

    engine.add_node(claim)
    engine.add_node(doc)

    engine.add_relation(
        doc_id,
        claim_id,
        "mentions",
    )

    result = engine.query_graph(
        GraphQueryRequest(node_id=claim_id)
    )

    stored_claim_node = next(
        node for node in result.nodes
        if node["id"] == str(claim_id)
    )

    assert stored_claim_node["status"] == "UNVERIFIED"
    assert stored_claim_node["extraction_confidence"] == 0.5

    # Die Engine hat exakt eine explizit hinzugefügte Relation.
    # Keine automatische semantische Ableitung.
    assert len(engine.graph.edges) == 1
