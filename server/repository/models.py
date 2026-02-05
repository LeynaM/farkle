from typing import Protocol


class Repository[T](Protocol):
    def add(self, item: T) -> None: ...

    def get(self) -> T | None: ...


class InMemoryRepository[T]:
    def __init__(self) -> None:
        self.items: list[T] = []

    def add(self, item: T) -> None:
        self.items.append(item)

    def get(self) -> list[T]:
        return self.items
