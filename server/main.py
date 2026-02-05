from typing import Annotated

from fastapi import Depends, FastAPI, WebSocket

from dependencies import get_room_repository
from repository.models import RoomRepository
from rooms.router import router as room_router

app = FastAPI()
app.include_router(room_router)

count = 0


@app.websocket("/ws/rooms/{room_id}")
async def websocket_endpoint(
    websocket: WebSocket,
    room_id: str,
    room_repository: Annotated[RoomRepository, Depends(get_room_repository)],
) -> None:
    global count  # noqa: PLW0603
    count += 1
    client_id = count
    room = room_repository.get_by_id(room_id)
    await room.connect(client_id, websocket)
    while True:
        data = await websocket.receive_text()
        await room.broadcast(f"Client {client_id} said: {data}")
