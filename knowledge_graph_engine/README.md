# Knowledge Graph Engine (`knowledge_graph_engine`)

Das `knowledge_graph_engine`-Modul ist eine eigenständige, lose gekoppelte Komponente des **Personal Epistemic Information System (PEIS)**. Es stellt einen strukturierten, gerichteten Graphen zur Verwaltung von PEIS-Entitäten und deren expliziten Beziehungen bereit.

## Zweck des Moduls
- Speicherung von PEIS-Entitäten (`Source`, `Document`, `Claim`, `Evidence`) als serialisierte Graphknoten.
- Verwaltung von **explizit** übergebenen, generischen Beziehungen zwischen diesen Entitäten.
- Bereitstellung performanter Abfrage- und Traversierungsfunktionen via `KnowledgeGraphProvider`.

## Architekturrolle & Abgrenzung
Das Modul folgt strikt der **Clean Architecture** und ist **epistemisch neutral**:
- **Knowledge Graph Engine** speichert explizite Beziehungen, bewertet diese aber nicht.
- **Abgrenzung zu `evidence_linking_engine`**: Die Linking Engine findet und schlägt Kandidatenbeziehungen vor; die Graph Engine speichert und strukturiert diese.
- **Abgrenzung zu `source_evaluation_engine`**: Qualitätsbewertungen von Quellen finden isoliert statt und werden lediglich als Attribut oder Knoten im Graphen gehalten.
- **Abgrenzung zu `evaluation_engine`**: Die eigentliche epistemische Validierung (Wahrheits- oder Statusänderungen von Claims) obliegt ausschließlich übergeordneten Analyse- oder Bewertungslogiken, niemals dem Graphenspeicher selbst.

## Interfaces
- `add_node(entity)`: Serialisiert und speichert ein PEIS-Modell.
- `add_relation(source_id, target_id, relation_type, attributes)`: Erstellt eine gerichtete Kante mit einem frei definierbaren generischen Relationstyp.
- `query_graph(request)`: Führt Nachbarschaftsabfragen mit Tiefenbegrenzung (`depth`) und Filtern aus.