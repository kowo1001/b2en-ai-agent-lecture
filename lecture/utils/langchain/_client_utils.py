import asyncio
from functools import lru_cache
from typing import Any, Optional

import httpx

DEFAULT_TIMEOUT = httpx.Timeout(timeout=600, connect=5.0)
DEFAULT_CONNECTION_LIMITS = httpx.Limits(max_connections=1000, max_keepalive_connections=100)


class _DefaultHttpxClient(httpx.Client):
    def __init__(self, **kwargs: Any) -> None:
        kwargs.setdefault("timeout", DEFAULT_TIMEOUT)
        kwargs.setdefault("limits", DEFAULT_CONNECTION_LIMITS)
        kwargs.setdefault("follow_redirects", True)
        super().__init__(**kwargs)


class _DefaultAsyncHttpxClient(httpx.AsyncClient):
    def __init__(self, **kwargs: Any) -> None:
        kwargs.setdefault("timeout", DEFAULT_TIMEOUT)
        kwargs.setdefault("limits", DEFAULT_CONNECTION_LIMITS)
        kwargs.setdefault("follow_redirects", True)
        super().__init__(**kwargs)


class _SyncHttpxClientWrapper(_DefaultHttpxClient):
    def __del__(self) -> None:
        if self.is_closed:
            return

        try:
            self.close()
        except Exception:  # noqa: S110
            pass


class _AsyncHttpxClientWrapper(_DefaultAsyncHttpxClient):

    def __del__(self) -> None:
        if self.is_closed:
            return

        try:
            asyncio.get_running_loop().create_task(self.aclose())
        except Exception:  # noqa: S110
            pass


def _build_sync_httpx_client(
    base_url: Optional[str], timeout: Any, verify: bool
) -> _SyncHttpxClientWrapper:
    return _SyncHttpxClientWrapper(
        base_url=base_url,
        timeout=timeout,
        verify=verify
    )


def _build_async_httpx_client(
    base_url: Optional[str], timeout: Any, verify: bool
) -> _AsyncHttpxClientWrapper:
    return _AsyncHttpxClientWrapper(
        base_url=base_url,
        timeout=timeout,
        verify=verify
    )


@lru_cache
def _cached_sync_httpx_client(
    base_url: Optional[str], timeout: Any, verify: bool
) -> _SyncHttpxClientWrapper:
    return _build_sync_httpx_client(base_url, timeout, verify)


@lru_cache
def _cached_async_httpx_client(
    base_url: Optional[str], timeout: Any, verify: bool
) -> _AsyncHttpxClientWrapper:
    return _build_async_httpx_client(base_url, timeout, verify)


def _get_default_httpx_client(
    base_url: Optional[str], timeout: Any, verify: bool = False
) -> _SyncHttpxClientWrapper:
    """Get default httpx client.

    Uses cached client unless timeout is ``httpx.Timeout``, which is not hashable.
    """
    try:
        hash(timeout)
    except TypeError:
        return _build_sync_httpx_client(base_url, timeout, verify)
    else:
        return _cached_sync_httpx_client(base_url, timeout, verify)


def _get_default_async_httpx_client(
    base_url: Optional[str], timeout: Any, verify: bool = False
) -> _AsyncHttpxClientWrapper:
    """Get default httpx client.

    Uses cached client unless timeout is ``httpx.Timeout``, which is not hashable.
    """
    try:
        hash(timeout)
    except TypeError:
        return _build_async_httpx_client(base_url, timeout, verify)
    else:
        return _cached_async_httpx_client(base_url, timeout, verify)
