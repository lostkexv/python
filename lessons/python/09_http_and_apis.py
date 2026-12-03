"""Lesson 09: HTTP concepts and API response handling (standard-library demo)."""

import json
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
from typing import Any


def build_user_agent_request(url: str) -> Request:
    """Build a basic HTTP request with a descriptive User-Agent header."""
    if not url.startswith(("https://", "http://")):
        raise ValueError("URL must begin with http:// or https://")
    return Request(url, headers={"User-Agent": "learning-lab/1.0"})


def parse_json_response(raw_data: bytes) -> Any:
    """Decode a JSON response body into Python values."""
    return json.loads(raw_data.decode("utf-8"))


def fetch_json(url: str, timeout: float = 10.0) -> Any:
    """Fetch JSON from a URL using the standard library.

    Only call this with a public API endpoint you are allowed to access.
    A timeout prevents the program from waiting forever.
    """
    if timeout <= 0:
        raise ValueError("Timeout must be positive.")
    request = build_user_agent_request(url)
    try:
        with urlopen(request, timeout=timeout) as response:
            return parse_json_response(response.read())
    except HTTPError as error:
        raise RuntimeError(f"The server returned HTTP {error.code}.") from error
    except URLError as error:
        raise RuntimeError(f"Could not reach the server: {error.reason}") from error


def main() -> None:
    print("This lesson demonstrates request construction and JSON parsing.")
    print(parse_json_response(b'{"language": "Python", "level": "beginner"}'))
    print("To make a real request, call fetch_json() with a public JSON API URL.")


if __name__ == "__main__":
    main()
