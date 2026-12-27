"""Shared privacy-safe sanitization for logs and browser diagnostics."""
from __future__ import annotations

import re
from urllib.parse import urlsplit, urlunsplit


_URL = re.compile(r"https?://[^\s<>'\"]+")
_AUTH = re.compile(r"(?i)\b(authorization\s*[:=]\s*)(?:bearer|basic)\s+[^\s,;]+")
_SECRET = re.compile(
    r"(?i)([\"']?(?:token|password|secret|api[_-]?key|access[_-]?key|client[_-]?secret)[\"']?\s*[:=]\s*[\"']?)[^\s,;\"']+"
)
_BEARER = re.compile(r"(?i)\bBearer\s+[A-Za-z0-9._~+/=-]{8,}")
_GITHUB_TOKEN = re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9_]{20,}|github_pat_[A-Za-z0-9_]{20,})\b")
_JWT = re.compile(r"\beyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\b")
_ANSI = re.compile(r"\x1B(?:[@-Z\\-_]|\[[0-?]*[ -/]*[@-~])")


def safe_url(value: str) -> str:
    """Keep URL origin/path while stripping credentials, query data and fragments."""
    try:
        parts = urlsplit(value)
        host = parts.netloc.rsplit("@", 1)[-1]
        return urlunsplit((parts.scheme, host, parts.path, "", ""))
    except ValueError:
        return "[invalid-url]"


def safe_text(value: str, limit: int = 260) -> str:
    """Bound diagnostics and redact URLs, bearer credentials, tokens and JWTs."""
    text = _ANSI.sub("", value or "")
    text = _URL.sub(lambda match: safe_url(match.group(0)), text)
    text = _AUTH.sub(r"\1[redacted]", text)
    text = _SECRET.sub(r"\1[redacted]", text)
    text = _BEARER.sub("Bearer [redacted]", text)
    text = _GITHUB_TOKEN.sub("[redacted-token]", text)
    text = _JWT.sub("[redacted-jwt]", text)
    return re.sub(r"[\r\n\t]+", " ", text).strip()[:max(0, limit)]


def sanitize_log_line(line: str, max_chars: int = 220) -> str:
    """Compatibility wrapper for sanitized workflow-log excerpts."""
    return safe_text(line, max_chars)
