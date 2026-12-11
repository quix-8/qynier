from abc import ABC, abstractmethod
from typing import Protocol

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
    def get_history(self):
        ...

    @abstractmethod
    def start(self):
        ...

    @abstractmethod
    def stop(self):
        ...
