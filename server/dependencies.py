from repository.models import RoomRepository

room_repository = RoomRepository()


def get_room_repository() -> RoomRepository:
    return room_repository
