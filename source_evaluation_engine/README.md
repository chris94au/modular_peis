# PEIS Source Evaluation Engine (`source_evaluation_engine`)

Das `source_evaluation_engine` Modul ist eine eigenständige, regelbasierte Komponente des **Personal Epistemic Information System (PEIS)** zur Bewertung der Informationsqualität von Quellen und Dokumenten.

## Architektur & Prinzipien
- **Regelbasierte Analyse**: Keine KI/LLM erforderlich. Die Bewertung erfolgt transparent über deterministische Heuristiken.
- **Keine ideologische Bewertung**: Es wird strikt **nicht** nach Wahrheit, politischer Richtung oder Moral bewertet, sondern ausschließlich nach formalen Qualitätsdimensionen:
  - **Transparenz** (Autoren, Herausgeber, Publikationsdatum, Quellenbeschreibung)
  - **Methodik** (wissenschaftliche/journalistische Struktur, Zitierungen, Datenbezug)
  - **Sprachqualität / Rhetorik** (Sachlichkeit, Vermeidung reißerischer/emotionaler Sprache)
- **Dependency Rule**: Importiert ausschließlich `peis_core` für Datenmodelle und Schnittstellen.

## Schnittstelle (Input → Verarbeitung → Output)
- **Input**: `Source` + `Document` (gemäß `peis_core`)
- **Verarbeitung**: Aggregation regelbasierter Scores für Transparenz, Methodik und Sprache.
- **Output**: `SourceEvaluation` (gemäß `peis_core`).

## Installationsanleitung

```bash
# Lokale Installation im Entwicklungsmodus
pip install -e .

# Inklusive Test- und Typprüfungs-Abhängigkeiten (pytest, mypy)
pip install -e ".[dev]"