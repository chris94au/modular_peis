from datetime import datetime, timezone
from uuid import uuid4
import re
from peis_core.models.claim import Claim
from peis_core.models.document import Document
from peis_core.models.source import Source, SourceType
from peis_core.models.evidence import Evidence, EvidenceType, EvidenceRelation
from evidence_linking_engine.dto.evidence_graph import EvidenceGraph
from evidence_linking_engine.dto.evidence_edge import EvidenceEdge
from evidence_linking_engine.exceptions import EvidenceLinkingError

STOPWORDS = {
    "der", "die", "das", "und", "in", "den", "von", "zu", "dem", "mit", "sich", "des", "auf", "für", "im", "an", "über", "daß", "sie", "ein", "eine", "einer", "eines", "einem", "einen", "wird", "ist", "werden", "aus", "er", "hat", "dass", "nach", "wurde", "bei", "um", "am", "sind", "noch", "wie", "wir", "so", "the", "a", "an", "and", "or", "at", "to", "for", "with", "is", "are", "was", "were", "be", "been", "being", "have", "has", "had", "do", "does", "did", "but", "if", "because", "as", "until", "while", "of", "by", "about", "against", "between", "into", "through", "during", "before", "after", "above", "below", "from", "up", "down", "out", "on", "off", "over", "under", "again", "further", "then", "once", "here", "there", "when", "where", "why", "how", "all", "any", "both", "each", "few", "more", "most", "other", "some", "such", "no", "nor", "not", "only", "own", "same", "than", "too", "very", "can", "will", "just", "should", "now"
}

def tokenize(text: str) -> set[str]:
    words = re.findall(r"\b\w+\b", text.lower())
    return {w for w in words if w not in STOPWORDS and len(w) > 1}

def jaccard_similarity(tokens_a: set[str], tokens_b: set[str]) -> float:
    if not tokens_a or not tokens_b:
        return 0.0
    intersection = len(tokens_a.intersection(tokens_b))
    union = len(tokens_a.union(tokens_b))
    return intersection / union if union > 0 else 0.0

class ClaimEvidenceMatcher:
    """
    Führt Candidate Retrieval und Relevanz-Assoziation (Evidence Linking) durch.
    
    Die Engine ermittelt rein syntaktisch bzw. heuristisch, ob ein Dokument 
    als potenzielle Evidenzquelle für einen Claim infrage kommt. 
    Sie führt KEINE epistemische Bewertung, Wahrheitsprüfung oder Statusänderung durch.
    """

    def __init__(self, min_similarity: float = 0.12):
        if not (0.0 <= min_similarity <= 1.0):
            raise EvidenceLinkingError("min_similarity muss zwischen 0.0 und 1.0 liegen.")
        self.min_similarity = min_similarity

    def link(
        self,
        claims: list[Claim],
        documents: list[Document],
        sources: list[Source] | None = None
    ) -> EvidenceGraph:
        if not claims:
            raise EvidenceLinkingError("Claim-Liste darf nicht leer sein.")

        source_map = {s.id: s for s in sources} if sources else {}

        generated_evidence: list[Evidence] = []
        generated_edges: list[EvidenceEdge] = []

        for claim in claims:
            claim_tokens = tokenize(claim.statement)
            best_doc: Document | None = None
            best_score: float = 0.0

            for doc in documents:
                doc_text = f"{doc.title} {doc.content}"
                doc_tokens = tokenize(doc_text)
                score = jaccard_similarity(claim_tokens, doc_tokens)
                if score > best_score:
                    best_score = score
                    best_doc = doc

            if best_doc and best_score >= self.min_similarity:
                # Standard-Mapping für EvidenceType
                evidence_type = EvidenceType.PRIMARY_SOURCE
                if best_doc.source_id and best_doc.source_id in source_map:
                    src = source_map[best_doc.source_id]
                    if src.source_type == SourceType.SCIENTIFIC_JOURNAL:
                        evidence_type = EvidenceType.SCIENTIFIC_PAPER
                    elif src.source_type == SourceType.DATABASE:
                        evidence_type = EvidenceType.STATISTIC
                    elif src.source_type == SourceType.GOVERNMENT:
                        # Semantic Hardening Korrektur: Regierungsquellen sind Primärquellen/Originaldaten
                        evidence_type = EvidenceType.PRIMARY_SOURCE

                strength = 0.5
                if best_doc.reliability_score is not None:
                    strength = best_doc.reliability_score
                elif best_doc.confidence_score is not None:
                    strength = best_doc.confidence_score

                now = datetime.now(timezone.utc)
                evidence_id = uuid4()

                evidence = Evidence(
                    id=evidence_id,
                    created_at=now,
                    updated_at=now,
                    claim_id=claim.id,
                    evidence_type=evidence_type,
                    relation=EvidenceRelation.RELATED,  # Semantic Hardening: Rein neutrale Verknüpfung
                    reference=f"{best_doc.title} ({best_doc.id})",
                    evidence_strength=strength
                )

                edge = EvidenceEdge(
                    claim_id=claim.id,
                    evidence_id=evidence_id,
                    document_id=best_doc.id
                )

                generated_evidence.append(evidence)
                generated_edges.append(edge)

        return EvidenceGraph(
            claims=list(claims),
            evidence=generated_evidence,
            edges=generated_edges
        )
