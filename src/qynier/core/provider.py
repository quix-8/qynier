from abc import ABC, abstractmethod


class Provider(ABC):
    def __init__(self, base_url: str, api_key: str, model: str): ...

    @abstractmethod
    def summarize(self): ...

    @abstractmethod
    def ask(self, question: str): ...
