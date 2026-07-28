from peis_core.models import Document


class MethodologyEvaluator:
    """
    Bewertet methodische Hinweise im Dokument.
    Bewertet nicht den Wahrheitsgehalt.
    """

    KEYWORDS = [
        "method",
        "methodik",
        "data",
        "daten",
        "analysis",
        "analyse",
        "study",
        "studie",
        "statistics",
        "statistik",
        "sample",
        "stichprobe"
    ]


    @classmethod
    def evaluate(
        cls,
        document: Document
    ) -> tuple[float, list[str]]:

        score = 0.0
        notes: list[str] = []


        content = document.content.lower()


        found = [
            keyword
            for keyword in cls.KEYWORDS
            if keyword in content
        ]


        if found:
            score += 0.5
            notes.append(
                f"Methodological indicators found: {', '.join(found)}"
            )
        else:
            notes.append(
                "No methodological indicators detected."
            )


        if len(document.content) > 500:
            score += 0.25
            notes.append(
                "Substantial document length."
            )


        if document.author:
            score += 0.25
            notes.append(
                "Author attribution supports traceability."
            )


        return min(score, 1.0), notes
