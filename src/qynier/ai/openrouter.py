from openai import OpenAI

from qynier.core.provider import Provider


class OpenRouterProvider(Provider):
    def __init__(self, base_url: str, api_key: str, model: str) -> None:
        self.model = model
        self.client = OpenAI(base_url=base_url, api_key=api_key)

    def summarize(self, context: str) -> str:
        return self._complete(
            system_prompt=(
                "Ты делаешь краткое саммари обсуждения в чате. "
                "Выдели основные темы и выводы, не добавляй информацию, которой нет в контексте."
            ),
            user_prompt=context,
        )

    def ask(self, question: str, context: str) -> str:
        return self._complete(
            system_prompt=(
                "Ты отвечаешь на вопросы по контексту чата. "
                "Опирайся только на предоставленный контекст; если ответа в нём нет, "
                "так и скажи."
            ),
            user_prompt=f"Контекст:\n{context}\n\nВопрос: {question}",
        )

    def _complete(self, system_prompt: str, user_prompt: str) -> str:
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
        )
        if not response.choices:
            raise RuntimeError("OpenRouter returned no choices")
        return response.choices[0].message.content or ""
