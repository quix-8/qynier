from abc import ABC, abstractmethod


class Provider(ABC):
    @abstractmethod
    def summarize(self, context: str) -> str: ...

    @abstractmethod
    def ask(self, question: str, context: str) -> str: ...
