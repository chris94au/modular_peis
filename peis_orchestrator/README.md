# PEIS Orchestrator Module

The **PEIS Orchestrator Module** provides the Application Service Layer for the Personal Epistemic Information System (PEIS). It handles end-to-end workflow execution across decoupled engines:

1. **Research**: Gathers raw source information based on user queries.
2. **Ingestion**: Normalizes and cleans raw document content.
3. **Storage**: Persists sources, documents, claims, and evidence securely via abstract contracts.
4. **Analysis**: Extracts structured claims and supporting evidence.
5. **Evaluation**: Assesses claim credibility and evidence strength.
6. **Report**: Synthesizes final actionable outputs and summaries.

## Architectural Integrity
- **Decoupled Interfaces**: Communicates solely through defined Python Protocols (Duck Typing & Interface Segregation).
- **Type Safety**: Fully typed with Python 3.12 type hints and validated via Pydantic v2 models.
- **Zero Global State**: Fully thread-safe instance injection.