from peis_core.models import Source, Document


class TransparencyEvaluator:
    """
    Bewertet ausschließlich vorhandene Transparenzmerkmale.
    Keine Bewertung der Qualität oder Glaubwürdigkeit der Quelle.
    """

    @staticmethod
    def evaluate(
        source: Source,
        document: Document
    ) -> tuple[float, list[str]]:

        score = 0.0
        notes: list[str] = []

        if source.description and len(source.description.strip()) >= 20:
            score += 0.25
            notes.append(
                "Source description available."
            )
        else:
            notes.append(
                "Source description missing or insufficient."
            )


        if document.author:
            score += 0.25
            notes.append(
                "Author information available."
            )
        else:
            notes.append(
                "Author information missing."
            )


        if document.publisher:
            score += 0.25
            notes.append(
                "Publisher information available."
            )
        else:
            notes.append(
                "Publisher information missing."
            )


        if document.publication_date:
            score += 0.25
            notes.append(
                "Publication date available."
            )
        else:
            notes.append(
                "Publication date missing."
            )


        return min(score, 1.0), notes
