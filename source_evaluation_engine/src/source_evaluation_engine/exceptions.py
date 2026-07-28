from peis_core.exceptions import PEISError


class EvaluationError(PEISError):
    """
    Basisexception für Evaluierungsfehler.
    """
    pass


class InvalidInputError(EvaluationError):
    """
    Ungültige oder unvollständige Eingabedaten.
    """
    pass


class RuleEvaluationError(EvaluationError):
    """
    Fehler innerhalb einer Bewertungsregel.
    """
    pass


__all__ = [
    "EvaluationError",
    "InvalidInputError",
    "RuleEvaluationError",
]
