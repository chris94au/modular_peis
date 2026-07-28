from datetime import datetime, timezone
from uuid import uuid4

from peis_core.interfaces import EvaluationProvider
from peis_core.models import (
    Source,
    Document,
    SourceEvaluation
)

from source_evaluation_engine.rules import (
    TransparencyEvaluator,
    MethodologyEvaluator,
    LanguageEvaluator
)

from source_evaluation_engine.exceptions import (
    InvalidInputError,
    RuleEvaluationError
)



class SourceEvaluationEngine(EvaluationProvider):

    """
    Regelbasierte Evaluierung formaler Qualitätsmerkmale.
    """


    def evaluate_document(
        self,
        source: Source,
        document: Document
    ) -> SourceEvaluation:


        if source is None or document is None:
            raise InvalidInputError(
                "Source and Document are required."
            )


        try:
            transparency, t_notes = (
                TransparencyEvaluator.evaluate(
                    source,
                    document
                )
            )

            methodology, m_notes = (
                MethodologyEvaluator.evaluate(
                    document
                )
            )

            rhetoric, l_notes = (
                LanguageEvaluator.evaluate(
                    document
                )
            )


        except Exception as exc:
            raise RuleEvaluationError(
                f"Evaluation failed: {exc}"
            ) from exc


        overall = round(
            transparency * 0.35
            +
            methodology * 0.40
            +
            rhetoric * 0.25,
            3
        )


        now = datetime.now(timezone.utc)


        return SourceEvaluation(
            id=uuid4(),
            created_at=now,
            updated_at=now,
            source_id=source.id,
            overall_score=overall,
            transparency_score=transparency,
            methodology_score=methodology,
            rhetorical_quality_score=rhetoric,
            evaluation_method="rule_based_v1",
            evaluator="SourceEvaluationEngine",
            notes=t_notes + m_notes + l_notes
        )


    def evaluate(
        self,
        source: Source
    ) -> SourceEvaluation:


        if source is None:
            raise InvalidInputError(
                "Source required."
            )


        now = datetime.now(timezone.utc)


        document = Document(
            id=uuid4(),
            created_at=now,
            updated_at=now,
            title=source.name,
            content=source.description or "",
            source_id=source.id,
            source_url=source.url,
            language="unknown"
        )


        return self.evaluate_document(
            source,
            document
        )
