What was the bug?

The HTTP client ignored tokens provided as plain dicts. When `Client.oauth2_token` was a dict (for example, deserialized JSON), the `request()` method neither refreshed an expired dict token nor set the Authorization header, so API requests were made without authentication.

Why did it happen?

The original code only checked for a missing token or an `OAuth2Token` instance and relied on the latter's `expired` property. Dict-shaped tokens were not treated as a valid token shape and thus were never validated or used for the header.

Why does the fix solve it?

The fix centralizes the “needs refresh” logic in `_needs_refresh()` and explicitly handles dict tokens: it reads `expires_at`, treats missing/malformed/expired values as stale, and triggers `refresh_oauth2()` when needed. After ensuring the token is fresh, the code sets the Authorization header from either an `OAuth2Token` or a dict `access_token`. This preserves backward compatibility while correctly supporting dict-shaped tokens.
