from typing import TypedDict, cast
from uuid import NAMESPACE_URL, uuid5

from aiogram.types import Message as TelegramMessage

from qynier.core.dataclasses import (
    Attachment,
    Chat,
    ChatID,
    IncomingCommand,
    Message,
    MessageID,
    User,
    UserID,
    WorkspaceID,
)


class TelegramOutcome(TypedDict):
    chat_id: int
    text: str


class TelegramAdapter:
    def __init__(self, message: TelegramMessage) -> None:
        self._message = message

    @staticmethod
    def _external_id(kind: str, value: int) -> UserID | ChatID | WorkspaceID | MessageID:
        identifier = uuid5(NAMESPACE_URL, f"qynier:telegram:{kind}:{value}")
        if kind == "user":
            return UserID(identifier)
        if kind == "chat":
            return ChatID(identifier)
        if kind == "workspace":
            return WorkspaceID(identifier)
        return MessageID(identifier)

    def _user(self) -> User:
        sender = self._message.from_user
        if sender is None:
            raise ValueError("Telegram message has no sender")
        return User(
            id=cast(UserID, self._external_id("user", sender.id)),
            name=sender.full_name,
        )

    def _chat(self) -> Chat:
        chat = self._message.chat
        return Chat(
            id=cast(ChatID, self._external_id("chat", chat.id)),
            workspace=cast(WorkspaceID, self._external_id("workspace", chat.id)),
            name=chat.title or chat.full_name,
        )

    def to_income(self) -> IncomingCommand | Message:
        text = self._message.text or self._message.caption or ""
        if text.startswith("/"):
            command, _, argument = text.partition(" ")
            return IncomingCommand(
                sender=self._user(),
                chat=self._chat(),
                name=command.removeprefix("/").partition("@")[0],
                arg=argument,
            )
        return Message(
            id=cast(MessageID, self._external_id("message", self._message.message_id)),
            chat=self._chat().id,
            text=text,
            attachment=cast(Attachment, None),
            sender=self._user(),
            datetime=self._message.date,
        )

    def to_outcome(self, text: str) -> TelegramOutcome:
        return {"chat_id": self._message.chat.id, "text": text}
