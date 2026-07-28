# PEIS Desktop Interface

Desktop Frontend des Personal Epistemic Information System.

Technologien:

- Electron
- React
- TypeScript
- Zod


## Architektur

Das Modul folgt Clean Architecture Prinzipien.

### Renderer

Verantwortlich für:

- Darstellung
- Benutzerinteraktion
- State Management


Keine:

- Businesslogik
- Validierung
- Backend-Kommunikation


### Main Process

Verantwortlich für:

- Dependency Injection
- Backend Adapter
- IPC Handling
- externe Navigation


### Datenvertrag

Alle Backend Responses werden durch Zod Runtime Validation geprüft.

Ungültige Daten erreichen niemals die UI.


## Sicherheit

Aktiv:

- contextIsolation
- nodeIntegration deaktiviert
- kein direkter Renderer-Zugriff auf Node APIs
- externe URLs ausschließlich über Electron Main Process


## Entwicklung


Installation:

```bash
npm install