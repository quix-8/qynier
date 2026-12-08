from dataclasses import dataclass
from datetime import datetime
from enum import Enum


@dataclass
class User:
    id: int
    display_name: str

@dataclass
class Chat:
    id: int
    name: str

@dataclass
class Workspace:
    id: int

@dataclass
class Message:
    id: int
    text: str
    sender: User
    datetime: datetime

@dataclass
class Membership:
    user_id: int
    workspace_id: int

@dataclass
class IncomingCommand:
    sender: User
    chat: Chat
    name: str
    arg: str

class CommandType(Enum):
    ASK = "ask"
    SUMMARIZE = "summarize"
