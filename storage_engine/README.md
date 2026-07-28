# PEIS Storage Engine (`storage_engine`)

Die **Storage Engine** ist ein unabhängiges Modul des **Personal Epistemic Information System (PEIS)**. Sie stellt die persistente Speicherschicht auf Basis von SQLAlchemy und SQLite bereit.

## Architektur & Design
* **Clean Architecture**: Strenge Trennung zwischen Domain-Modellen (`peis_core.models.Document`), ORM-Modellen (`DocumentORM`) und der Schnittstellenimplementierung (`SQLiteStorageProvider`).
* **PostgreSQL-Readiness**: Dank plattformunabhängiger Typen (`GUID`, SQLAlchemy Standardtypen) kann die Verbindungszeichenfolge (`connection_string`) nahtlos von SQLite auf PostgreSQL umgestellt werden, ohne den Anwendungscode zu ändern.
* **Interface-Konformität**: Implementiert das generische `StorageProvider[Document]`-Interface aus `peis_core`.

## API-Methoden
* `save_document(document: Document) -> None` / `save(entity)`: Persistiert oder aktualisiert ein Dokument.
* `get_document(id: EntityID) -> Document` / `load(id)`: Ruft ein Dokument anhand seiner UUID ab.
* `delete(id: EntityID) -> None`: Löscht ein Dokument.
* `search_documents(query: str, limit: int = 10) -> list[Document]`: Durchsucht Titel und Inhalte.

## Installationsanleitung

```bash
# Modul im Entwicklungsmodus installieren
pip install -e .

# Inklusive Test-Abhängigkeiten
pip install -e ".[dev]"

# Storage Engine (PEIS Infrastructure Component)

Die Storage Engine ist ein zertifizierter Adapter für den **PEIS Core**.

## Architektur
- **Keine eigenen Domain Models**: Nutzt ausschließlich `peis_core.models.Document`.
- **Dependency Flow**: `adapters` -> `ports` -> `peis_core` (PEIS Core importiert niemals die Storage Engine).

## Unterstützte Datenbanken
- SQLite (mit Thread-Isolation über StaticPool)
- PostgreSQL (Vorbereitet über SQLAlchemy ORM Mappings)

## Migrationen
Datenbank-Schemas werden ausschließlich über Alembic verwaltet. `Base.metadata.create_all()` ist im Produktivcode deaktiviert.

Markdown:
# PEIS Storage Engine (`storage_engine`)

Die **Storage Engine** ist eine persistente Infrastrukturkomponente des **Personal Epistemic Information System (PEIS)**. Sie stellt die Datenbankschicht über SQLAlchemy und SQLite (sowie vorbereitet für PostgreSQL) bereit und implementiert strikt das `StorageProvider`-Interface aus `peis_core v1.0.1`.

## Architektur & Design

* **Adapter für PEIS Core**: Die Storage Engine besitzt keine eigenen Domain-Modelle. Alle Entitäten (`Document`) werden direkt aus `peis_core.models` importiert.
* **Dependency Rule**: 
  ```text
  adapters (SQLAlchemy)
      |
      v
  ports (StorageProvider Interface)
      |
      v
  peis_core