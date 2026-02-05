from repository.models import InMemoryRepository, Repository
from rooms.models import Room

room_repository: Repository[Room] = InMemoryRepository()


def get_room_repository() -> Repository[Room]:
    return room_repository
