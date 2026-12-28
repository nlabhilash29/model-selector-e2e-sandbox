"""Install fake model SDKs so the sample agent can be imported offline."""

from __future__ import annotations

import sys
import types
from typing import Any
from unittest.mock import MagicMock


CANNED = "synthetic-offline-reply"


def _openai_response(text: str = CANNED) -> Any:
    message = types.SimpleNamespace(content=text)
    choice = types.SimpleNamespace(message=message)
    return types.SimpleNamespace(choices=[choice])


def _anthropic_response(text: str = CANNED) -> Any:
    block = types.SimpleNamespace(text=text)
    return types.SimpleNamespace(content=[block])


def install_fake_sdks() -> dict[str, MagicMock]:
    """Put stub SDK modules on sys.modules. No network and no API keys."""
    calls: dict[str, MagicMock] = {}

    openai_mod = types.ModuleType("openai")

    class OpenAI:
        def __init__(self, *args: Any, **kwargs: Any) -> None:
            create = MagicMock(return_value=_openai_response())
            calls["openai"] = create
            completions = types.SimpleNamespace(create=create)
            self.chat = types.SimpleNamespace(completions=completions)

    openai_mod.OpenAI = OpenAI
    sys.modules["openai"] = openai_mod

    anthropic_mod = types.ModuleType("anthropic")

    class Anthropic:
        def __init__(self, *args: Any, **kwargs: Any) -> None:
            create = MagicMock(return_value=_anthropic_response())
            calls["anthropic"] = create
            self.messages = types.SimpleNamespace(create=create)

    anthropic_mod.Anthropic = Anthropic
    sys.modules["anthropic"] = anthropic_mod

    litellm_mod = types.ModuleType("litellm")
    litellm_create = MagicMock(return_value=_openai_response())
    calls["litellm"] = litellm_create
    litellm_mod.completion = litellm_create
    sys.modules["litellm"] = litellm_mod

    langchain_mod = types.ModuleType("langchain_openai")

    class ChatOpenAI:
        def __init__(self, *args: Any, **kwargs: Any) -> None:
            self.model = kwargs.get("model")
            invoke = MagicMock(return_value=CANNED)
            calls["langchain"] = invoke
            self.invoke = invoke

    langchain_mod.ChatOpenAI = ChatOpenAI
    sys.modules["langchain_openai"] = langchain_mod

    return calls
