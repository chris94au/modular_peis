import json
from datetime import datetime, timezone
from uuid import uuid4

from peis_core.interfaces.analysis_provider import AnalysisProvider
from peis_core.models.document import Document
from peis_core.models.claim import Claim, ClaimStatus

from ai_analysis_engine.dto.analysis_dto import AnalysisDTO
from ai_analysis_engine.dto import (
    AnalysisResult,
    Argument
)

from ai_analysis_engine.exceptions import (
    AIAnalysisProviderError,
    DocumentTooLargeError,
)

from ai_analysis_engine.interfaces.full_analysis_provider import (
    FullAnalysisProvider,
)

from ai_analysis_engine.interfaces.llm_provider import LLMProvider


class AIAnalysisEngine(
    AnalysisProvider,
    FullAnalysisProvider
):
    """
    Produktionsnahe AI Analysis Engine.

    Implementiert:
    - peis_core AnalysisProvider
    - FullAnalysisProvider
    """

    def __init__(
        self,
        llm_provider: LLMProvider,
        max_document_chars: int = 50000,
    ):
        self.llm_provider = llm_provider
        self.max_document_chars = max_document_chars


    def analyze(
        self,
        document: Document
    ) -> list[Claim]:
        """
        PEIS Core kompatible Analyse.

        Liefert ausschließlich Claims.
        """

        result = self.analyze_full(document)

        return result.claims


    def analyze_full(
        self,
        document: Document
    ) -> AnalysisResult:
        """
        Führt eine vollständige epistemische Analyse durch.
        """

        if len(document.content) > self.max_document_chars:
            raise DocumentTooLargeError(
                f"Dokumentenlänge ({len(document.content)}) "
                f"überschreitet Maximum "
                f"{self.max_document_chars} Zeichen."
            )


        system_prompt = """
Du bist eine präzise epistemische Analyse-Engine.

Analysiere den gegebenen Text und liefere ausschließlich
ein gültiges JSON-Objekt.

Verwende exakt dieses Schema:

{
  "summary": "Zusammenfassung des Textes",

  "claims": [
    {
      "statement": "Aussage",
      "claim_type": "FACTUAL",
      "extraction_confidence": 0.95
    }
  ],

  "arguments": [
    {
      "premise": "Prämisse",
      "conclusion": "Schlussfolgerung",
      "confidence": 0.90
    }
  ]
}

Keine Markdown-Blöcke.
Keine zusätzlichen Erklärungen.
Nur JSON.
""".strip()


        user_prompt = (
            f"Titel: {document.title}\n\n"
            f"Inhalt:\n{document.content}"
        )


        raw_response = self.llm_provider.generate(
            prompt=user_prompt,
            system_prompt=system_prompt,
        )


        dto = self._parse_and_validate_response(
            raw_response
        )


        now = datetime.now(timezone.utc)

        claims: list[Claim] = []

        for claim_dto in dto.claims:

            claims.append(
                Claim(
                    id=uuid4(),
                    created_at=now,
                    updated_at=now,
                    statement=claim_dto.statement,
                    claim_type=claim_dto.claim_type,
                    status=ClaimStatus.UNVERIFIED,
                    document_id=document.id,
                    extraction_confidence=(
                        claim_dto.extraction_confidence
                    ),
                )
            )


        arguments = [
            Argument(
                premise=item.premise,
                conclusion=item.conclusion,
                confidence=item.confidence,
            )
            for item in dto.arguments
        ]


        return AnalysisResult(
            summary=dto.summary,
            claims=claims,
            arguments=arguments,
        )


    @staticmethod
    def extract_json(
        text: str
    ) -> dict:
        """
        Extrahiert JSON auch aus LLM-Antworten
        mit Markdown-Codeblöcken.
        """

        text = text.strip()


        if "```" in text:

            parts = text.split("```")

            for part in parts:

                cleaned = part.strip()

                if cleaned.lower().startswith("json"):
                    cleaned = cleaned[4:].strip()

                if cleaned.startswith("{"):
                    text = cleaned
                    break


        decoder = json.JSONDecoder()


        try:
            obj, _ = decoder.raw_decode(text)
            return obj


        except json.JSONDecodeError:

            start = text.find("{")

            if start == -1:
                raise AIAnalysisProviderError(
                    "Keine JSON-Struktur gefunden."
                )


            try:
                obj, _ = decoder.raw_decode(
                    text[start:]
                )

                return obj


            except json.JSONDecodeError as e:

                raise AIAnalysisProviderError(
                    f"Ungültige JSON-Struktur: {e}"
                ) from e



    def _parse_and_validate_response(
        self,
        raw_text: str
    ) -> AnalysisDTO:
        """
        Parsed und validiert LLM-Ausgabe.
        """

        try:
            data = self.extract_json(raw_text)

        except AIAnalysisProviderError:
            raise

        except Exception as e:

            raise AIAnalysisProviderError(
                f"JSON Verarbeitung fehlgeschlagen: {e}"
            ) from e


        try:

            return AnalysisDTO.model_validate(
                data
            )


        except Exception as e:

            raise AIAnalysisProviderError(
                "Validierung gegen AnalysisDTO "
                f"fehlgeschlagen: {e}"
            ) from e
