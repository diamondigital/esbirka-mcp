"""HTTP klient pro e-Legislativa (eleg) a e-Sbírka (esbirka) API."""

from __future__ import annotations

import base64
import os
from typing import Any
from urllib.parse import quote

import httpx


class ApiError(Exception):
    """Chyba vrácená z API."""

    def __init__(self, status_code: int, payload: Any, url: str):
        self.status_code = status_code
        self.payload = payload
        self.url = url
        super().__init__(f"API {status_code} on {url}: {payload}")


_BASE_ENV = {
    "esbirka": "ESBIRKA_API_BASE_URL",
    "eleg": "ELEG_API_BASE_URL",
}


def _base_url(api: str) -> str:
    env_name = _BASE_ENV.get(api)
    if not env_name:
        raise RuntimeError(f"Neznámé API '{api}'")
    url = os.environ.get(env_name)
    if not url:
        raise RuntimeError(
            f"{env_name} není nastaven. Doplň ho do .env nebo prostředí."
        )
    return url.rstrip("/")


def _token() -> str:
    token = os.environ.get("TOKEN")
    if not token:
        raise RuntimeError("TOKEN není nastaven. Doplň ho do .env nebo prostředí.")
    return token


def _headers() -> dict[str, str]:
    return {
        "esel-api-access-key": _token(),
        "Accept": "application/json",
    }


def encode_path_param(value: Any) -> str:
    """URL-enkóduje hodnotu path parametru včetně lomítek (např. /sb/2012/89)."""
    return quote(str(value), safe="")


def _clean_params(params: dict[str, Any] | None) -> dict[str, Any]:
    if not params:
        return {}
    return {k: v for k, v in params.items() if v is not None}


def request_json(
    api: str,
    method: str,
    path: str,
    *,
    query: dict[str, Any] | None = None,
    body: Any = None,
    timeout: float = 30.0,
) -> Any:
    """Provede HTTP request a vrátí JSON odpověď."""
    url = f"{_base_url(api)}{path}"
    with httpx.Client(timeout=timeout) as client:
        response = client.request(
            method,
            url,
            headers=_headers(),
            params=_clean_params(query),
            json=body,
        )
    if response.status_code >= 400:
        try:
            payload = response.json()
        except Exception:
            payload = response.text
        raise ApiError(response.status_code, payload, url)
    if not response.content:
        return None
    ct = response.headers.get("content-type", "")
    if "application/json" in ct:
        return response.json()
    return response.text


def request_bytes(
    api: str,
    method: str,
    path: str,
    *,
    query: dict[str, Any] | None = None,
    timeout: float = 60.0,
) -> dict[str, Any]:
    """Provede HTTP request a vrátí binární obsah jako base64."""
    url = f"{_base_url(api)}{path}"
    with httpx.Client(timeout=timeout) as client:
        response = client.request(
            method, url, headers=_headers(), params=_clean_params(query)
        )
    if response.status_code >= 400:
        try:
            payload = response.json()
        except Exception:
            payload = response.text
        raise ApiError(response.status_code, payload, url)
    return {
        "content_type": response.headers.get("content-type", "application/octet-stream"),
        "size_bytes": len(response.content),
        "content_base64": base64.b64encode(response.content).decode("ascii"),
    }
