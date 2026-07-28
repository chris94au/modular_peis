from datetime import datetime, timezone
from uuid import UUID
from ingestion_engine.dto import RawDocument
from ingestion_engine.services import IngestionEngineService


def test_ingest_html_document():
    html_content = """
    <html>
        <head>
            <title>Test HTML Title</title>
            <meta property="article:published_time" content="2026-03-30T12:00:00Z">
        </head>
        <body>
            <h1>Main Heading</h1>
            <p>Dies ist ein deutscher Textabschnitt für den HTML-Test.</p>
        </body>
    </html>
    """
    raw_doc = RawDocument(
        raw_text=html_content,
        url="https://example.com/article",
        metadata={"category": "test"}
    )
    
    service = IngestionEngineService()
    doc = service.ingest(raw_doc)
    
    assert isinstance(doc.id, UUID)
    assert doc.title == "Test HTML Title"
    assert "Dies ist ein deutscher Textabschnitt" in doc.content
    assert doc.source_url == "https://example.com/article"
    assert doc.publication_date == datetime(2026, 3, 30, 12, 0, 0, tzinfo=timezone.utc)
    assert doc.language == "de"
    assert doc.metadata["category"] == "test"
    assert doc.metadata["source_url"] == "https://example.com/article"


def test_ingest_pdf_text_document():
    pdf_text = """
    Jahresbericht 2025
    
    Dies ist der extrahierte Text aus einer PDF-Datei. Er enthält mehrere Zeilen
    und technische Kennzahlen.
    """
    raw_doc = RawDocument(
        raw_text=pdf_text,
        url=None,
        metadata={"author": "Max Mustermann"}
    )
    
    service = IngestionEngineService()
    doc = service.ingest(raw_doc)
    
    assert isinstance(doc.id, UUID)
    assert doc.title == "Jahresbericht 2025"
    assert "extrahierter Text aus einer PDF-Datei" in doc.content
    assert doc.source_url is None
    assert doc.language == "de"
    assert doc.metadata["author"] == "Max Mustermann"


def test_ingest_rss_article():
    rss_item_text = """
    Breaking News: PEIS 1.0 released
    
    Today, the core architecture of PEIS has been finalized and published.
    """
    raw_doc = RawDocument(
        raw_text=rss_item_text,
        url="https://news.example.com/item/1",
        metadata={"publication_date": "2026-03-30"}
    )
    
    service = IngestionEngineService()
    doc = service.ingest(raw_doc)
    
    assert isinstance(doc.id, UUID)
    assert doc.title == "Breaking News: PEIS 1.0 released"
    assert doc.language == "en"
    assert doc.publication_date == datetime(2026, 3, 30, 0, 0, 0)