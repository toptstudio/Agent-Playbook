#!/usr/bin/env python3
"""Verify configured Pages files against the exact checked-out deployment."""
from __future__ import annotations

import hashlib
import json
import math
import os
import re
import sys
import time
from pathlib import Path, PurePosixPath
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qsl, unquote, urlencode, urljoin, urlsplit, urlunsplit
from urllib.request import Request, urlopen


def env_array(name: str, default: list[str]) -> list[str]:
    raw = os.getenv(name)
    if not raw:
        return default
    value = json.loads(raw)
    if not isinstance(value, list) or not all(isinstance(item, str) for item in value):
        raise ValueError(f"{name} must be a JSON array of strings")
    return value


def validate_site_url(value: str) -> str:
    try:
        parts = urlsplit(value)
        hostname = parts.hostname
        _ = parts.port
    except ValueError as exc:
        raise ValueError("SITE_URL is malformed") from exc
    if (
        parts.scheme not in {"https", "http"}
        or not parts.netloc
        or not hostname
        or parts.username is not None
        or parts.password is not None
        or parts.query
        or parts.fragment
        or any(char.isspace() for char in parts.netloc)
    ):
        raise ValueError("SITE_URL must be an HTTP(S) origin/path without credentials, query or fragment")
    if re.search(r"%(?:2f|5c|00)", parts.path, re.IGNORECASE):
        raise ValueError("SITE_URL path must not encode separators or NUL")
    decoded_path = unquote(parts.path)
    if any(segment in {".", ".."} for segment in decoded_path.split("/")):
        raise ValueError("SITE_URL path must not contain traversal segments")
    return value.rstrip("/") + "/"


def validate_relative_path(value: str, name: str) -> str:
    if not value or value.startswith("/") or "\\" in value:
        raise ValueError(f"{name} entries must be non-empty relative POSIX paths")
    parts = urlsplit(value)
    if parts.scheme or parts.netloc or parts.query or parts.fragment:
        raise ValueError(f"{name} entries must not contain a URL, query or fragment")
    decoded = unquote(parts.path)
    if re.search(r"%(?:2f|5c|00)", value, re.IGNORECASE):
        raise ValueError(f"{name} entries must not encode path separators or NUL")
    path = PurePosixPath(decoded)
    if path.is_absolute() or any(segment in {".", ".."} for segment in decoded.split("/")) or "\x00" in decoded:
        raise ValueError(f"{name} entries must stay inside the checked-out repository")
    return value


def validate_paths(values: list[str], name: str) -> list[str]:
    checked = [validate_relative_path(value, name) for value in values]
    if len(set(checked)) != len(checked):
        raise ValueError(f"{name} must not contain duplicate paths")
    return checked


def validate_retry_delays(value: str) -> list[int | float]:
    try:
        delays = json.loads(value)
    except json.JSONDecodeError as exc:
        raise ValueError("RETRY_DELAYS must be valid JSON") from exc
    if (
        not isinstance(delays, list)
        or len(delays) > 2
        or any(
            isinstance(delay, bool)
            or not isinstance(delay, (int, float))
            or not math.isfinite(delay)
            or delay < 0
            or delay > 120
            for delay in delays
        )
    ):
        raise ValueError("RETRY_DELAYS must contain up to two finite delays from 0 to 120 seconds")
    return delays


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def fetch(url: str, attempt: int) -> tuple[int, str, bytes]:
    parts = urlsplit(url)
    query = list(parse_qsl(parts.query, keep_blank_values=True))
    query.append(("_ts_agent_verify", f"{os.getenv('DEPLOYMENT_SHA', '')[:12]}-{attempt}-{int(time.time())}"))
    fresh_url = urlunsplit((parts.scheme, parts.netloc, parts.path, urlencode(query), ""))
    request = Request(fresh_url, headers={
        "Cache-Control": "no-cache, no-store, max-age=0",
        "Pragma": "no-cache",
        "Expires": "0",
        "User-Agent": "ToptStudio-Pages-Verifier/1.0",
    })
    with urlopen(request, timeout=25) as response:
        return response.status, response.headers.get_content_type(), response.read()


def resolve_repo_file(path: str, root: Path | None = None) -> Path:
    """Resolve a configured file and prevent symlinks escaping the checkout."""
    base = (root or Path.cwd()).resolve()
    candidate = (base / Path(path)).resolve()
    if not candidate.is_relative_to(base):
        raise ValueError(f"Configured path resolves outside the checked-out repository: {path}")
    return candidate


def verify_one(site_url: str, path: str, attempt: int, category: str) -> None:
    validate_relative_path(path, "file paths")
    local_path = resolve_repo_file(path)
    if not local_path.is_file():
        raise FileNotFoundError(f"Expected {category} is missing from deployed checkout: {path}")
    expected = local_path.read_bytes()
    url = urljoin(site_url, path)
    status, content_type, actual = fetch(url, attempt)
    if status != 200:
        raise RuntimeError(f"{path}: HTTP {status}")
    if not actual:
        raise RuntimeError(f"{path}: server returned an empty response")
    expected_hash = sha256(expected)
    actual_hash = sha256(actual)
    if expected_hash != actual_hash:
        raise RuntimeError(f"{path}: live content is stale or differs from the deployed commit")
    print(f"OK {category}: {path} (HTTP {status}, {content_type}, SHA-256 {actual_hash[:16]})")


def main() -> int:
    site_url = validate_site_url(os.getenv("SITE_URL", "").strip())
    deployment_sha = os.getenv("DEPLOYMENT_SHA", "")
    if not re.fullmatch(r"[0-9a-fA-F]{40}", deployment_sha):
        raise ValueError("DEPLOYMENT_SHA must be the exact 40-character source commit SHA")
    html_files = validate_paths(env_array("EXPECTED_FILES", ["index.html"]), "EXPECTED_FILES")
    asset_files = validate_paths(env_array("ASSET_FILES", []), "ASSET_FILES")
    if not html_files and not asset_files:
        raise ValueError("Configure at least one HTML page or asset to verify")
    if set(html_files).intersection(asset_files):
        raise ValueError("A path must not be listed as both an HTML page and an asset")
    retry_delays = validate_retry_delays(os.getenv("RETRY_DELAYS", "[10,20]"))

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
