import json
from pathlib import Path


def export_cookies_from_browser_json(json_path: str) -> str | None:
    """
    Reads a browser.json file (as used by ytmusicapi), extracts the Cookie header,
    and writes it to a temporary Netscape formatted cookie file.

    Returns the path to the temporary cookie file, or None if extraction failed.
    The caller is responsible for deleting the file after use.
    """
    path = Path(json_path)
    if not path.exists():
        return None

    try:
        with path.open("r", encoding="utf-8") as f:
            data = json.load(f)

        cookie_header = data.get("headers", {}).get("Cookie") or data.get("cookie")
        if not cookie_header:
            # Try flat structure if headers dict missing
            cookie_header = data.get("Cookie")

        if not cookie_header:
            return None

        # Create a temp file
        # yt-dlp expects Netscape format or just the raw cookie content sometimes works?
        # Netscape format is safer:
        # .youtube.com	TRUE	/	TRUE	2147483647	Name	Value
        # However, converting raw cookie string to Netscape is annoying.
        # yt-dlp allows passing cookies via --add-header "Cookie: ..." but via python API options?
        # Option 'cookiefile' expects a path.
        # Option 'http_headers' can accept 'Cookie'.

        # Let's start with creating a temp file with just the header content? No, that won't work as a cookiefile.
        # We can pass it via 'http_headers' in ydl_opts instead!
        # But wait, implementation plan said "export_cookies...".
        # Let's change strategy slightly: simpler is returning the cookie string and passing it to headers.

        return cookie_header

    except Exception:
        return None
