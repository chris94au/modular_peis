import logging
from typing import Optional, Dict, Any
from bs4 import BeautifulSoup
from peis_core.exceptions import PEISError

logger = logging.getLogger(__name__)

class HTMLParserService:
    @staticmethod
    def parse_snippet(html_content: str, max_length: int = 200) -> str:
        try:
            soup = BeautifulSoup(html_content, "html.parser")
            for script in soup(["script", "style"]):
                script.extract()
            text = soup.get_text(separator=" ")
            lines = (line.strip() for line in text.splitlines())
            chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
            text = " ".join(chunk for chunk in chunks if chunk)
            if len(text) > max_length:
                return text[:max_length] + "..."
            return text
        except Exception as e:
            logger.error(f"Failed to parse HTML snippet: {e}", exc_info=True)
            raise PEISError(f"Failed to parse HTML snippet: {e}") from e

    @staticmethod
    def extract_metadata(html_content: str) -> Dict[str, Any]:
        try:
            soup = BeautifulSoup(html_content, "html.parser")
            title = soup.title.string if soup.title and soup.title.string else ""
            return {"title": title.strip()}
        except Exception as e:
            logger.error(f"Failed to extract HTML metadata: {e}", exc_info=True)
            raise PEISError(f"Failed to extract HTML metadata: {e}") from e
