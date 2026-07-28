# PEIS Core Contracts (`peis_core`) - Version 1.0.1 (FROZEN)

Das `peis_core` Modul ist die eingefrorene, fundamentale Vertragsschicht des **Personal Epistemic Information System (PEIS)**. 

## Zweck des Moduls
Dieses Modul stellt ausschließlich domänenspezifische Datenstrukturen (Models), Enumerations (Enums) und Schnittstellenverträge (Interfaces) bereit. 

**Wichtig:** Dieses Modul weiß absolut nichts über:
- Web Recherche, Crawling oder HTTP-Requests
- Datenbanken, ORMs oder Speichermedien
- Embeddings, Vektorsuchen oder LLM-Modelle (KI)
- User Interfaces (UI) oder Frontends

## Neue Konzepte in Version 1.0.1
* **`EntityModel`**: Alle langlebigen Entitäten erben von `EntityModel`, welches standardmäßig eine UUID (`id`) sowie `created_at` und `updated_at` Timestamps erzwingt.
* **Strikte Pydantic Validierung (`extra="forbid"`)**: Alle Modelle lehnen unbekannte Felder ab. Zuweisungen mit Tippfehlern oder unerwarteten Parametern lösen sofort einen `ValidationError` aus.
* **`ClaimStatus`**: Beschreibt den epistemischen Zustand eines Claims (`UNVERIFIED`, `SUPPORTED`, `REFUTED`, `DISPUTED`).
* **`evidence_strength`**: Umbenannt von `strength` im Evidenz-Modell für klarere semantische Trennung.
* **Entkoppelter `ResearchReport`**: Reports speichern keine vollständigen Objektbäume mehr, sondern referenzieren Entitäten rein über Listen von IDs (`claim_ids`, `evidence_ids`, `source_ids`).

## Architekturrolle (Dependency Rule)
Die Architektur von PEIS folgt strikt der Clean Architecture:
* **ERLAUBT:** Jedes externe Modul importiert ausschließlich `peis_core`.
* **VERBOTEN:** `peis_core` importiert niemals andere Module.

## Übersicht der Modelle & Interfaces
- **Modelle**: `Document`, `Source`, `SourceType`, `Claim`, `ClaimType`, `ClaimStatus`, `Evidence`, `EvidenceType`, `EvidenceRelation`, `SearchRequest`, `SearchResult`, `SourceEvaluation`, `ResearchReport`.
- **Interfaces**: `DocumentProvider`, `SearchProvider`, `AnalysisProvider`, `StorageProvider[T]`, `EvaluationProvider`.

## Installationsanleitung

```bash
# Lokale Installation im Entwicklungsmodus
pip install -e .

# Inklusive Test-Abhängigkeiten (pytest, mypy)
pip install -e ".[dev]"