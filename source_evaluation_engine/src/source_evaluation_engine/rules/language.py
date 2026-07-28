from peis_core.models import Document


class LanguageEvaluator:
    """
    Bewertet rhetorische Merkmale.
    Keine Bewertung von Sprache, Meinung oder Position.
    """

    SENSATIONAL_TERMS = [
        "skandal",
        "schockierend",
        "unglaublich",
        "katastrophe",
        "lüge",
        "shocking",
        "scandal",
        "unbelievable",
        "disaster",
        "hoax"
    ]


    @classmethod
    def evaluate(
        cls,
        document: Document
    ) -> tuple[float, list[str]]:

        score = 1.0
        notes = []


        content = document.content.lower()


        found = [
            term
            for term in cls.SENSATIONAL_TERMS
            if term in content
        ]


        if found:
            penalty = min(
                len(found) * 0.15,
                0.6
            )

            score -= penalty

            notes.append(
                f"Emotionally loaded terms detected: {', '.join(found)}"
            )


        if document.content.count("!") > 3:
            score -= 0.15
            notes.append(
                "High number of exclamation marks."
            )


        return max(score, 0.0), notes
