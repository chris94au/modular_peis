from peis_core.exceptions import PEISError

class KnowledgeGraphError(PEISError):
    """Basis-Exception für die Knowledge Graph Engine."""
    pass

class NodeNotFoundError(KnowledgeGraphError):
    """Wird geworfen, wenn ein Knoten im Graphen nicht gefunden wird."""
    pass

class InvalidGraphOperationError(KnowledgeGraphError):
    """Wird geworfen, wenn eine ungültige Graph-Operation oder ungültige Validierung auftritt."""
    pass
