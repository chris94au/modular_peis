from datetime import datetime
from dateutil import parser

class MetadataExtractor:
    @staticmethod
    def extract_date(date_input: str | datetime | None) -> datetime | None:
        if not date_input:
            return None
        if isinstance(date_input, datetime):
            return date_input
        try:
            return datetime.fromisoformat(date_input.replace('Z', '+00:00'))
        except ValueError:
            try:
                return parser.parse(date_input)
            except Exception:
                return None
