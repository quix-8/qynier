from abc import ABC, abstractmethod
from typing import Protocol

from qynier.core.dataclasses import ChatID

class BaseAdapter(Protocol):

    def to_income(self):
        ...

    def to_outcome(self):
        ...

class Platform(ABC):

    @abstractmethod
    def register_commands(self):
        ...

    @abstractmethod
    def get_history(self, chat_id: ChatID):
        ...

    @abstractmethod
    async def start(self) -> None:
        ...

    @abstractmethod
    async def stop(self) -> None:
        ...
