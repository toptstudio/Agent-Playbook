#!/usr/bin/env python3
"""Verify configured GitHub Pages HTML and asset files against this checkout.

Environment variables:
  SITE_URL          Published site root URL, e.g. https://example.github.io/project/
  DEPLOYMENT_SHA    Exact source commit being deployed (for reporting only)
  EXPECTED_FILES    JSON array of paths, e.g. ["index.html","privacy.html"]
  ASSET_FILES       JSON array of assets, e.g. ["icon.svg","favicon.ico"]
  RETRY_DELAYS      Optional JSON array, default [10,20] seconds
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
import time
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qsl, urlencode, urljoin, urlsplit, urlunsplit
from urllib.request import Request, urlopen


def env_array(name: str, default: list[str]) -> list[str]:
    raw = os.getenv(name)
    if not raw:
        return default
    value = json.loads(raw)
    if not isinstance(value, list) or not all(isinstance(x, str) for x in value):
        raise ValueError(f"{name} must be a JSON array of strings")
    return value


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def fetch(url: str, attempt: int) -> tuple[int, str, bytes]:
    parts = urlsplit(url)
    query = list(parse_qsl(parts.query, keep_blank_values=True))
    query.append(("_ts_agent_verify", f"{os.getenv('DEPLOYMENT_SHA','')[:12]}-{attempt}-{int(time.time())}"))
    fresh_url = urlunsplit((parts.scheme, parts.netloc, parts.path, urlencode(query), parts.fragment))
    request = Request(fresh_url, headers={
        "Cache-Control": "no-cache, no-store, max-age=0",
        "Pragma": "no-cache",
        "Expires": "0",
        "User-Agent": "ToptStudio-Pages-Verifier/1.0",
    })
    with urlopen(request, timeout=25) as response:
        return response.status, response.headers.get_content_type(), response.read()


def verify_one(site_url: str, path: str, attempt: int, category: str) -> None:
    local_path = Path(path)
    if not local_path.is_file():
        raise FileNotFoundError(f"Expected {category} is missing from deployed checkout: {path}")
    expected = local_path.read_bytes()
    url = urljoin(site_url.rstrip("/") + "/", path.lstrip("/"))
    status, content_type, actual = fetch(url, attempt)
    if status != 200:
        raise RuntimeError(f"{path}: HTTP {status}")
    if not actual:
        raise RuntimeError(f"{path}: server returned an empty response")
    if sha256(expected) != sha256(actual):
        raise RuntimeError(f"{path}: live content is stale or differs from the deployed commit")
    print(f"OK {category}: {path} (HTTP {status}, {content_type}, SHA-256 {sha256(actual)[:16]})")


def main() -> int:
    site_url = os.getenv("SITE_URL", "").strip()
    if not site_url.startswith(("https://", "http://")):
        raise ValueError("SITE_URL must be an absolute HTTP(S) URL")
    deployment_sha = os.getenv("DEPLOYMENT_SHA", "unknown")
    html_files = env_array("EXPECTED_FILES", ["index.html"])
    asset_files = env_array("ASSET_FILES", [])
    retry_delays = json.loads(os.getenv("RETRY_DELAYS", "[10,20]"))
    if not isinstance(retry_delays, list) or len(retry_delays) > 2 or not all(isinstance(x, (int,float)) and x >= 0 for x in retry_delays):
        raise ValueError("RETRY_DELAYS must be a JSON array of up to two non-negative numbers")

    attempts = len(retry_delays) + 1
    last_error: Exception | None = None
    print(f"Verifying {site_url} against deployment {deployment_sha} ({attempts} attempts maximum).")
    for attempt in range(1, attempts + 1):
        print(f"\nAttempt {attempt}/{attempts}")
        try:
            for path in html_files:
                verify_one(site_url, path, attempt, "HTML")
            for path in asset_files:
                verify_one(site_url, path, attempt, "asset")
            print(f"\nSUCCESS: all configured pages and assets match deployment {deployment_sha}.")
            return 0
        except (HTTPError, URLError, TimeoutError, OSError, RuntimeError, ValueError) as error:
            last_error = error
            print(f"Attempt {attempt} did not verify: {error}")
            if attempt < attempts:
                delay = retry_delays[attempt - 1]
                print(f"Retrying after {delay} seconds with a new cache-busting URL...")
                time.sleep(delay)
    print(f"\nFAILED: live site did not match deployment {deployment_sha} after {attempts} attempts: {last_error}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"Configuration or verification error: {exc}", file=sys.stderr)
        raise SystemExit(2)
