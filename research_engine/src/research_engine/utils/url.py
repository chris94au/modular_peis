from urllib.parse import (
    urlparse,
    urlunparse,
    parse_qsl,
    urlencode
)


def normalize_url(url: str) -> str:

    if not url:
        return ""

    parsed = urlparse(url.strip())

    scheme = parsed.scheme.lower()
    netloc = parsed.netloc.lower()

    if scheme == "http" and netloc.endswith(":80"):
        netloc = netloc[:-3]

    if scheme == "https" and netloc.endswith(":443"):
        netloc = netloc[:-4]


    path = parsed.path.rstrip("/") or "/"


    query_params = parse_qsl(
        parsed.query,
        keep_blank_values=True
    )

    filtered = [
        (key, value)
        for key, value in query_params
        if not (
            key.lower().startswith("utm_")
            or key.lower() in {
                "fbclid",
                "gclid"
            }
        )
    ]


    query = urlencode(filtered)


    return urlunparse(
        (
            scheme,
            netloc,
            path,
            "",
            query,
            ""
        )
    )
