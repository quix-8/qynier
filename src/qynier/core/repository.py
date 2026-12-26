from abc import ABC, abstractmethod

from .dataclasses import Chat, ChatID, ID, Message, User, UserID, Workspace, WorkspaceID


class DataRepo(ABC):
    @abstractmethod
    def get_chat_history(self, chat_id: ChatID):
        ...

    @abstractmethod
    def get_workspace_history(self, workspace_id: WorkspaceID):
        ...

    @abstractmethod
    async def push_message(self, msg: Message):
        ...

    @abstractmethod
    def add_user(self, user: User):
        ...

    @abstractmethod
    def update_user(self, user: User):
        ...

    @abstractmethod
    def remove_user(self, user_id: UserID):
        ...

    @abstractmethod
    def add_workspace(self, workspace: Workspace):
        ...

    @abstractmethod
    def update_workspace(self, workspace: Workspace):
        ...

    @abstractmethod
    def remove_workspace(self, workspace_id: WorkspaceID):
        ...

    @abstractmethod
    def add_chat(self, chat: Chat):
        ...

    @abstractmethod
    def update_chat(self, chat: Chat):
        ...

    @abstractmethod
    def remove_chat(self, chat_id: ChatID):
        ...

    @abstractmethod
    def exists(self, entity_id: ID) -> bool:
        ...

    @abstractmethod
    def auth_user(self, key):
        ...
