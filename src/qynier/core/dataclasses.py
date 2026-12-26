from abc import ABC
from dataclasses import dataclass
from datetime import datetime
from enum import Enum
from typing import Awaitable, Callable, Literal
from uuid import UUID

@dataclass(frozen=True)
class ID(ABC):
    value: UUID

@dataclass(frozen=True)
class UserID(ID):
    value: UUID

@dataclass(frozen=True)
class ChatID(ID):
    value: UUID

@dataclass(frozen=True)
class WorkspaceID(ID):
    value: UUID

@dataclass(frozen=True)
class MessageID(ID):
    value: UUID

@dataclass(frozen=True)
class Attachment:
    kind: Literal["voice", "image", "file"]
    mime: str
    fetch: Callable[[], Awaitable[bytes]]
    duration: float | None = None
    transcript: str | None = None

# Нужно разобратсья логином и паролем или ключем или линком
@dataclass(frozen=True)
class User:
    id: UserID
    name: str

@dataclass(frozen=True)
class Chat:
    id: ChatID
    workspace: WorkspaceID
    name: str

@dataclass(frozen=True)
class Workspace:
    id: WorkspaceID

@dataclass(frozen=True)
class Message:
    id: MessageID
    chat: ChatID
    text: str
    attachment: Attachment | None
    sender: User
    datetime: datetime

@dataclass(frozen=True)
class Membership:
    user_id: UserID
    workspace_id: WorkspaceID

@dataclass(frozen=True)
class IncomingCommand:
    sender: User
    chat: Chat
    name: str
    arg: str

class CommandType(Enum):
    ASK = "ask"
    SUMMARIZE = "summarize"
