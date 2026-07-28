# PEIS AI Analysis Engine (`peis_ai_analysis_engine`)

Das Modul **AI Analysis Engine** ist eine unabhängige Komponente des Personal Epistemic Information Systems (PEIS) für semantische Textanalysen und Claim-Extraktionen.

## Architektur & Clean Architecture Prinzipien
- **Interface-basierter Entwurf**: Die Engine arbeitet ausschließlich gegen das abstrakte `LLMProvider`-Interface.
- **Infrastruktur-Trennung**: Konkrete Protokolle wie Ollama oder OpenAI-kompatible APIs sind als eigenständige Adapter unter `adapters/` gekapselt.
- **Interne DTO-Schicht**: LLM-JSON-Antworten werden über Pydantic-DTOs (`AnalysisDTO`) validiert und fehlerfrei in `peis_core`-konforme `Claim`-Objekte überführt.
- **Fehlerhandling**: Netzwerkausfälle und Parsing-Fehler werden konsistent auf `peis_core.exceptions.ProviderError` gemappt.

## Installation
```bash
pip install -e .
pip install -e ".[dev]"