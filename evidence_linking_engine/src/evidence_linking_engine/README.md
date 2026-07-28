# Evidence Linking Engine (PEIS Version 1.0)

Das Modul `evidence_linking_engine` ist ausschließlich für **Candidate Retrieval** und **Evidence Linking (Relevance Association)** verantwortlich.

## Epistemic Guardrails
- **Keine Wahrheitsbewertung**: Die Engine bewertet nicht, ob eine Aussage wahr oder falsch ist.
- **Keine Status-Modifikation**: Der `ClaimStatus` von Eingabe-Claims bleibt zu 100% unverändert.
- **Neutrale Relation**: Alle generierten Evidenzen verwenden die Beziehung `EvidenceRelation.RELATED`. Dies drückt ausschließlich aus, dass eine potenziell relevante Dokumentreferenz gefunden wurde, jedoch keine inhaltliche Bestätigung oder Widerlegung vorliegt.
- **Nachgelagerte Verantwortung**: Die eigentliche epistemische Validierung und Bewertung erfolgt in späteren Komponenten (z.B. `evaluation_engine`).