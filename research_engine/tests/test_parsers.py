import pytest
from research_engine.parsers.html_parser import HTMLParserService
from research_engine.parsers.rss_parser import RSSParser

def test_html_parser_snippet():
    html = "<html><head><title>Test Page</title></head><body><script>var x = 1;</script><p>Hello World</p></body></html>"
    snippet = HTMLParserService.parse_snippet(html)
    assert "Hello World" in snippet
    assert "var x = 1" not in snippet

    meta = HTMLParserService.extract_metadata(html)
    assert meta["title"] == "Test Page"

def test_rss_parser():
    rss_xml = """<?xml version="1.0"?>
    <rss version="2.0">
      <channel>
        <item>
          <title>RSS Item Title</title>
          <link>https://example.com/rss-item</link>
          <description>This is a test description.</description>
          <pubDate>Wed, 02 Jul 2026 10:00:00 GMT</pubDate>
        </item>
      </channel>
    </rss>
    """
    results = RSSParser.parse(rss_xml)
    assert len(results) == 1
    assert results[0]["title"] == "RSS Item Title"
    assert results[0]["url"] == "https://example.com/rss-item"
    assert results[0]["snippet"] == "This is a test description."
    assert results[0]["source_type"] == "rss"
