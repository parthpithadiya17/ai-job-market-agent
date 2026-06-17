from langfuse import Langfuse
from app.core.config import settings

_client = None


class _NoopGeneration:
    def end(self, **kwargs):
        return None


class _NoopTrace:
    def generation(self, **kwargs):
        return _NoopGeneration()


def _get_client():
    global _client

    if not settings.LANGFUSE_PUBLIC_KEY or not settings.LANGFUSE_SECRET_KEY:
        return None

    if _client is None:
        _client = Langfuse(
            public_key=settings.LANGFUSE_PUBLIC_KEY,
            secret_key=settings.LANGFUSE_SECRET_KEY,
            host=settings.LANGFUSE_HOST,
        )

    return _client


def trace(**kwargs):
    client = _get_client()

    if client is None:
        return _NoopTrace()

    return client.trace(**kwargs)


def event(**kwargs):
    client = _get_client()

    if client is None:
        return None

    return client.event(**kwargs)


class _LangfuseProxy:
    def trace(self, **kwargs):
        return trace(**kwargs)

    def event(self, **kwargs):
        return event(**kwargs)


langfuse = _LangfuseProxy()
