from typing import Annotated

from fastapi import APIRouter, Depends, status

from dependencies import get_room_repository
from repository.models import Repository
from rooms.models import Room
from utils.generate_id import generate_id

router = APIRouter(
    prefix="/rooms",
    tags=["rooms"],
    responses={404: {"description": "Not found"}},
)

RoomRepository = Annotated[Repository[Room], Depends(get_room_repository)]


@router.get("/")
async def read_rooms(
    room_repository: RoomRepository,
) -> list[Room]:
    return room_repository.get()


@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_room(
    room_repository: RoomRepository,
) -> Room:
    room_id = generate_id()
    new_room = Room(id=room_id)
    room_repository.add(new_room)
    return new_room
