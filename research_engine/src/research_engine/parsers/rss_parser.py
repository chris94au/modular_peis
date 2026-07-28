from typing import List, Dict, Any
import xml.etree.ElementTree as ET
from datetime import datetime
from email.utils import parsedate_to_datetime
import logging
from peis_core.exceptions import PEISError

logger = logging.getLogger(__name__)

class RSSParser:
    @staticmethod
    def parse(xml_content: str, source_type: str = "rss") -> List[Dict[str, Any]]:
        results: List[Dict[str, Any]] = []
        try:
            root = ET.fromstring(xml_content)
            items = root.findall(".//item")
            if not items:
                items = root.findall("{http://www.w3.org/2005/Atom}entry")
                for item in items:
                    try:
                        title_el = item.find("{http://www.w3.org/2005/Atom}title")
                        link_el = item.find("{http://www.w3.org/2005/Atom}link")
                        summary_el = item.find("{http://www.w3.org/2005/Atom}summary") or item.find("{http://www.w3.org/2005/Atom}content")
                        updated_el = item.find("{http://www.w3.org/2005/Atom}updated") or item.find("{http://www.w3.org/2005/Atom}published")
                        
                        title = title_el.text if title_el is not None and title_el.text else "No Title"
                        url = link_el.attrib.get("href", "") if link_el is not None else ""
                        snippet = summary_el.text if summary_el is not None and summary_el.text else ""
                        
                        pub_date = None
                        if updated_el is not None and updated_el.text:
                            try:
                                pub_date = datetime.fromisoformat(updated_el.text.replace("Z", "+00:00"))
                            except ValueError as e:
                                logger.warning(f"Failed to parse Atom updated date: {e}", exc_info=True)
                                pub_date = None
                                
                        results.append({
                            "title": title,
                            "url": url,
                            "snippet": snippet[:200],
                            "publication_date": pub_date,
                            "source_type": source_type
                        })
                    except Exception as e:
                        logger.warning(f"Skipping malformed Atom entry due to error: {e}", exc_info=True)
                        continue
            else:
                for item in items:
                    try:
                        title_el = item.find("title")
                        link_el = item.find("link")
                        desc_el = item.find("description")
                        date_el = item.find("pubDate")
                        
                        title = title_el.text if title_el is not None and title_el.text else "No Title"
                        url = link_el.text if link_el is not None and link_el.text else ""
                        snippet = desc_el.text if desc_el is not None and desc_el.text else ""
                        
                        pub_date = None
                        if date_el is not None and date_el.text:
                            try:
                                pub_date = parsedate_to_datetime(date_el.text)
                            except Exception as e:
                                logger.warning(f"Failed to parse RSS pubDate: {e}", exc_info=True)
                                pub_date = None
                                
                        results.append({
                            "title": title,
                            "url": url,
                            "snippet": snippet[:200],
                            "publication_date": pub_date,
                            "source_type": source_type
                        })
                    except Exception as e:
                        logger.warning(f"Skipping malformed RSS item due to error: {e}", exc_info=True)
                        continue
        except ET.ParseError as e:
            logger.error(f"XML Parse error in RSS feed: {e}", exc_info=True)
            raise PEISError(f"XML Parse error in RSS feed: {e}") from e
        return results
