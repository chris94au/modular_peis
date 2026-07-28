from datetime import datetime, timezone
from uuid import uuid4
from peis_core.models.report import ResearchReport
from report_generation_engine.dto.research_data import ResearchData
from report_generation_engine.exceptions import ReportGenerationError

class ReportGenerationEngine:
    """
    Engine zur reinen Transformation von ResearchData in einen peis_core ResearchReport.
    Führt absolut keine Web-Recherche, externe API-Aufrufe oder Datenbankspeicherungen durch.
    """

    def generate_report(self, data: ResearchData) -> ResearchReport:
        """
        Transformiert strukturierte Forschungsdaten in einen entkoppelten ResearchReport.
        Extrahiert automatisch alle Entity-IDs für die referenzbasierte Speicherung.
        """
        
        now = datetime.now(timezone.utc)

        claim_ids = [claim.id for claim in data.claims]
        evidence_ids = [ev.id for ev in data.evidence]
        source_ids = [source.id for source in data.sources]

        report = ResearchReport(
            id=uuid4(),
            created_at=now,
            updated_at=now,
            question=data.question,
            summary=data.summary,
            claim_ids=claim_ids,
            evidence_ids=evidence_ids,
            source_ids=source_ids,
            uncertainties=data.uncertainties
        )
        return report
