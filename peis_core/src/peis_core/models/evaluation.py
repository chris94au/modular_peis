from pydantic import Field
from peis_core.models.common import EntityModel, EntityID

class SourceEvaluation(EntityModel):
    """Bewertung der Informationsqualität einer Quelle (neutral bezüglich politischer/moralischer Position)."""
    source_id: EntityID = Field(..., description="ID der bewerteten Quelle")
    overall_score: float = Field(..., ge=0.0, le=1.0, description="Gesamtbewertung der Qualität")
    transparency_score: float = Field(..., ge=0.0, le=1.0, description="Bewertung der Transparenz (z.B. Autorennennung, Finanzierung)")
    methodology_score: float = Field(..., ge=0.0, le=1.0, description="Bewertung der journalistischen/wissenschaftlichen Methodik")
    rhetorical_quality_score: float = Field(..., ge=0.0, le=1.0, description="Bewertung der Neutralität/Sachlichkeit der Sprache")
    evaluation_method: str = Field(..., min_length=1, description="Methode der Bewertung (z.B. 'rule_based_v1', 'llm_assisted', 'human_review')")
    evaluator: str | None = Field(None, description="Optionaler Name oder ID des Evaluators")
    notes: list[str] = Field(default_factory=list, description="Qualitative Notizen zur Bewertung")
