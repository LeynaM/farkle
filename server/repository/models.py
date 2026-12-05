from typing import Protocol

from rooms.models import Room


class Item[K](Protocol):
    id: K


class Repository[T, K](Protocol):
    def add(self, item: T) -> None: ...

    def get(self) -> list[T]: ...

    def get_by_id(self, item_id: K) -> T | None: ...


class InMemoryRepository[T: Item, K]:
    def __init__(self) -> None:
        self.items: dict[K, T] = {}

    def add(self, item: T) -> None:
        self.items[item.id] = item

    def get(self) -> list[T]:
        return list(self.items.values())

    def get_by_id(self, item_id: K) -> T | None:
        return self.items.get(item_id)


class RoomRepository(InMemoryRepository[Room, str]): ...
