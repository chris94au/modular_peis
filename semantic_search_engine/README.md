# PEIS Semantic Search Engine (`peis-semantic-search-engine`)

Das `peis-semantic-search-engine`-Modul ist eine eigenständige Komponente des **Personal Epistemic Information System (PEIS)**. Es implementiert eine performante, lokale Vektorsuch-Pipeline, die strikt auf die Core-Verträge (`peis_core`) abgestimmt ist.

## Architektur & Clean Architecture Prinzipien
* **Abhängigkeitsrichtung**: Importiert ausschließlich `peis_core`. Es besteht keinerlei Kopplung zu anderen Modulen (Ingestion, Research, Storage oder UI).
* **Pipeline**:
  Text ➔ Embedding Service (`embeddings.py`) ➔ Vector Index (`FAISS IndexFlatIP`) ➔ Similarity Search (`SearchProvider`)

## Mathematische Grundlage der Suche
Das Modul nutzt den FAISS-Index `IndexFlatIP` (Inner Product) mit **normalisierten Vektoren** (`normalize_embeddings=True`).
Für normalisierte Vektoren $a$ und $b$ gilt:
$$\cos(a,b) = a \cdot b$$
Dadurch entspricht das Skalarprodukt exakt der Kosinus-Ähnlichkeit, was hochpräzise semantische Suchergebnisse bei minimalem Overhead gewährleistet.

## Modellwahl (`intfloat/multilingual-e5-base`)
Als Standardmodell wird **`intfloat/multilingual-e5-base`** verwendet. 
* **Begründung**: E5 ist ein State-of-the-Art multilinguales Embedding-Modell mit hervorragender Leistung in europäischen Sprachen (insbesondere Deutsch und Englisch). Es unterstützt retrieval-spezifische Präfixe (`passage: ` und `query: `), was die Suchqualität im Vergleich zu generischen Modellen signifikant erhöht.

## Installation
```bash
# Lokale Installation im Entwicklungsmodus
pip install -e .

# Inklusive Test-Abhängigkeiten
pip install -e ".[dev]"