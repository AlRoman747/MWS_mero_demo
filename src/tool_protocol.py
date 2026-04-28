from typing import Protocol


class Tool(Protocol):
    name: str
    description: str

    def can_handle(self, query: str) -> bool:
        """Проверка, что запрос валидный"""
        ...

    def run(self, query: str) -> str:
        """Запуск agent's tool"""
        ...