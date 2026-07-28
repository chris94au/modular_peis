# PEIS Report Generation Engine (`report_generation_engine`)

Das `report_generation_engine` Modul ist eine eigenständige Komponente des **Personal Epistemic Information System (PEIS)**. Es ist ausschließlich für die strukturierte Transformation von Recherche- und Analysedaten in konsolidierte Forschungsberichte (`ResearchReport`) verantwortlich.

## Architektur & Prinzipien
* **Keine Recherche:** Es werden keine externen Datenquellen, Webseiten oder APIs abgefragt.
* **Keine Speicherung:** Das Modul führt keine Persistenz- oder Datenbankoperationen aus.
* **Pure Transformation:** Konvertiert strukturierte Eingabedaten (`ResearchData`) rein deterministisch in das standardisierte `ResearchReport`-Format gemäß `peis_core`.
* **Clean Architecture & SOLID:** Strikte Trennung von DTOs, Business-Logik und Fehlern.

## Architekturgrenzen

Die Engine erzeugt keine neuen Claims,
bewertet keine Evidenz und verändert keine Domain-Entities.
Sie erstellt ausschließlich referenzbasierte ResearchReports.

---

## Installationsanleitung

```bash
# Lokale Entwicklungsumgebung installieren (inkl. peis_core Abhängigkeit)
pip install -e .

# Inklusive Test-Abhängigkeiten
pip install -e ".[dev]"