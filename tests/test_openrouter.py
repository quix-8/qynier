from types import SimpleNamespace
from unittest.mock import patch

import pytest

from qynier.ai.openrouter import OpenRouterProvider


def _response(content: str | None) -> SimpleNamespace:
    return SimpleNamespace(
        choices=[SimpleNamespace(message=SimpleNamespace(content=content))]
    )


@patch("qynier.ai.openrouter.OpenAI")
def test_summarize_uses_configured_model_and_returns_content(openai_cls) -> None:
    openai_cls.return_value.chat.completions.create.return_value = _response("summary")

    provider = OpenRouterProvider(
        "https://openrouter.ai/api/v1", "test-key", "test/model"
    )

    assert provider.summarize("chat context") == "summary"

    openai_cls.assert_called_once_with(
        base_url="https://openrouter.ai/api/v1", api_key="test-key"
    )
    call = openai_cls.return_value.chat.completions.create.call_args.kwargs
    assert call["model"] == "test/model"
    assert call["messages"][-1] == {"role": "user", "content": "chat context"}


@patch("qynier.ai.openrouter.OpenAI")
def test_ask_passes_question_and_context(openai_cls) -> None:
    openai_cls.return_value.chat.completions.create.return_value = _response("answer")

    provider = OpenRouterProvider("url", "key", "model")

    assert provider.ask("What happened?", "chat context") == "answer"

    call = openai_cls.return_value.chat.completions.create.call_args.kwargs
    user_prompt = call["messages"][-1]["content"]
    assert "chat context" in user_prompt
    assert "What happened?" in user_prompt


@patch("qynier.ai.openrouter.OpenAI")
def test_empty_content_returns_empty_string(openai_cls) -> None:
    openai_cls.return_value.chat.completions.create.return_value = _response(None)

    provider = OpenRouterProvider("url", "key", "model")

    assert provider.summarize("context") == ""


@patch("qynier.ai.openrouter.OpenAI")
def test_no_choices_raises(openai_cls) -> None:
    openai_cls.return_value.chat.completions.create.return_value = SimpleNamespace(
        choices=[]
    )

    provider = OpenRouterProvider("url", "key", "model")

    with pytest.raises(RuntimeError):
        provider.summarize("context")
