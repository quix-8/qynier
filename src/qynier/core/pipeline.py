from abc import ABC, abstractmethod
from .provider import Provider


class App(ABC):
    def __init__(self, provider: Provider, ): ...

    @abstractmethod
    def run(self): ...
