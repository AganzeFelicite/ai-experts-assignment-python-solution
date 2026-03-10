from __future__ import annotations

from typing import Any, Dict, Optional, Union

import requests
from datetime import datetime, timezone

from .tokens import OAuth2Token


class Client:
    def __init__(self) -> None:
        self.oauth2_token: Union[OAuth2Token, Dict[str, Any], None] = None
        self.session = requests.Session()

    def refresh_oauth2(self) -> None:
        self.oauth2_token = OAuth2Token(access_token="fresh-token", expires_at=10**10)

    def _needs_refresh(self) -> bool:
        token = self.oauth2_token
        # No token present -> need refresh
        if not token:
            return True

        # If it's an OAuth2Token instance, use its `expired` property
        if isinstance(token, OAuth2Token):
            return token.expired

        # If token is a dict (e.g., from JSON), validate the expires_at field
        if isinstance(token, dict):
            expires_at_value = token.get("expires_at")
            if expires_at_value is None:
                return True
            try:
                now_ts = int(datetime.now(tz=timezone.utc).timestamp())
                return int(expires_at_value) <= now_ts
            except Exception:
                # Treat malformed expires_at values as stale
                return True

        # Unknown token shape; be conservative and refresh
        return True

    def request(
        self,
        method: str,
        path: str,
        *,
        api: bool = False,
        headers: Optional[Dict[str, str]] = None,
    ) -> Dict[str, Any]:
        if headers is None:
            headers = {}

        if api:
            # Determine whether we need to refresh the token (delegated to helper).
            if self._needs_refresh():
                self.refresh_oauth2()

            # Set Authorization header from whichever token type we now have.
            if isinstance(self.oauth2_token, OAuth2Token):
                headers["Authorization"] = self.oauth2_token.as_header()
            elif isinstance(self.oauth2_token, dict) and "access_token" in self.oauth2_token:
                headers["Authorization"] = f"Bearer {self.oauth2_token['access_token']}"

        req = requests.Request(method=method, url=f"https://example.com{path}", headers=headers)
        prepared = self.session.prepare_request(req)

        return {
            "method": method,
            "path": path,
            "headers": dict(prepared.headers),
        }