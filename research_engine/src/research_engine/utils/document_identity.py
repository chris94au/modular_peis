from uuid import UUID, uuid5, NAMESPACE_URL
import hashlib

from research_engine.utils.url import normalize_url


def create_document_id(
    url: str | None,
    fallback_content: str = ""
) -> UUID:
    """
    Creates a deterministic document identity.

    Priority:
    1. Normalized URL
    2. Content fingerprint (title/snippet)
    3. Fail if no identity information exists
    """

    normalized = normalize_url(url) if url else ""

    if normalized:
        return uuid5(
            NAMESPACE_URL,
            normalized
        )

    content = fallback_content.strip()

    if content:
        content_hash = hashlib.sha256(
            content.encode("utf-8")
        ).hexdigest()

        return uuid5(
            NAMESPACE_URL,
            f"urn:peis:content:{content_hash}"
        )

    raise ValueError(
        "Cannot create document identity without URL or content"
    )
