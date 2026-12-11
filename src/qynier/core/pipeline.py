from abc import ABC, abstractmethod

from .platform import Platform
from .provider import Provider
from .repository import DataRepo

class Pipeline(ABC):
    def __init__(self, provider: Provider, database: DataRepo): ...

    @abstractmethod
    def ask(self):
        ...

    @abstractmethod
    def summarize(self):
        ...

    @abstractmethod
    def push_history(self):
        ...

class App(ABC):
    def __init__(self, pipeline: Pipeline, bot: Platform): ...

    @abstractmethod
    def run(self): ...
