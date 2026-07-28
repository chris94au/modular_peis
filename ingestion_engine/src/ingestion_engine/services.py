import uuid
from datetime import datetime, timezone
from peis_core.models import Document
from ingestion_engine.dto import RawDocument
from ingestion_engine.extractors.html_extractor import HTMLExtractor
from ingestion_engine.extractors.text_cleaner import TextCleaner
from ingestion_engine.extractors.metadata_extractor import MetadataExtractor
from ingestion_engine.extractors.language_detector import LanguageDetector


class IngestionEngineService:
    def ingest(self, raw_document: RawDocument) -> Document:
        raw_text = raw_document.raw_text
        
        # Erkennung ob HTML oder reiner Text (z.B. PDF / RSS)
        is_html = any(tag in raw_text.lower() for tag in ["<html", "<body", "<div", "<p>"])
        
        extracted_title = None
        extracted_date_str = None
        
        if is_html:
            html_extractor = HTMLExtractor()
            html_data = html_extractor.extract(raw_text)
            content = html_data["content"]
            extracted_title = html_data["title"]
            extracted_date_str = html_data["publication_date_str"]
        else:
            content = raw_text
            
        # Textbereinigung
        cleaned_content = TextCleaner.clean(content)
        
        # Titel ermitteln
        title = raw_document.metadata.get("title")
        if not title:
            title = extracted_title
        if not title or title == "Untitled Document":
            lines = cleaned_content.splitlines()
            if lines:
                title = lines[0][:100]
            else:
                title = "Untitled Document"
                
        # Publikationsdatum ermitteln und auf UTC normalisieren
        pub_date = None
        date_source = raw_document.metadata.get("publication_date") or extracted_date_str
        if date_source:
            extracted_dt = MetadataExtractor.extract_date(date_source)
            if extracted_dt:
                if extracted_dt.tzinfo is None:
                    pub_date = extracted_dt.replace(tzinfo=timezone.utc)
                else:
                    pub_date = extracted_dt.astimezone(timezone.utc)
            
        # Sprache ermitteln
        language = raw_document.metadata.get("language")
        if not language:
            language = LanguageDetector.detect_language(cleaned_content)
            
        # ID und Zeitstempel zusammenstellen
        doc_id = uuid.uuid4()
        now = datetime.now(timezone.utc)
        created_at = pub_date if pub_date is not None else now

        combined_metadata = dict(raw_document.metadata)
        if raw_document.url:
            combined_metadata["source_url"] = raw_document.url
            
        return Document(
            id=doc_id,
            created_at=created_at,
            updated_at=now,
            publication_date=pub_date,
            title=title,
            content=cleaned_content,
            source_url=raw_document.url,
            language=language,
            metadata=combined_metadata
        )