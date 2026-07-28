from bs4 import BeautifulSoup
from ingestion_engine.exceptions import ExtractionError
from ingestion_engine.interfaces.document_extractor import DocumentExtractor


class HTMLExtractor(DocumentExtractor):

    def extract(self, raw: str) -> dict:
        try:
            soup = BeautifulSoup(raw, "html.parser")

            for element in soup(
                ["script", "style", "nav", "footer", "header", "aside"]
            ):
                element.decompose()

            title = "Untitled Document"

            if soup.title and soup.title.string:
                title = soup.title.string.strip()

            elif soup.find("meta", property="og:title"):
                title = soup.find(
                    "meta",
                    property="og:title"
                ).get("content", "").strip()

            elif soup.find("h1"):
                title = soup.find("h1").get_text().strip()

            text = soup.get_text(separator="\n")

            pub_date_str = None

            meta_date = (
                soup.find(
                    "meta",
                    property="article:published_time"
                )
                or soup.find(
                    "meta",
                    attrs={"name": "publication_date"}
                )
                or soup.find(
                    "meta",
                    attrs={"name": "date"}
                )
            )

            if meta_date and meta_date.get("content"):
                pub_date_str = meta_date["content"]

            return {
                "title": title,
                "content": text,
                "publication_date_str": pub_date_str
            }

        except Exception as e:
            raise ExtractionError(
                f"Fehler beim Parsen des HTML-Inhalts: {e}"
            ) from e
