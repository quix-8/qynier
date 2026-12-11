from abc import ABC, abstractmethod

from .dataclasses import ChatID, Message, User, WorkspaceID


class DataRepo(ABC):
    @abstractmethod
    def get_chat_history(self, chat_id: ChatID):
        ...

    @abstractmethod
    def get_workspace_history(self, workspace_id: WorkspaceID):
        ...

    @abstractmethod
    def push_message(self, msg: Message):
        ...

    @abstractmethod
    def add_user(self, user: User):
        ...

    @abstractmethod
    def auth_user(self, key):
        ...
