from fastapi import WebSocket
from pydantic import BaseModel, Field


class Room(BaseModel):
    id: str
    active_connections: dict[str, WebSocket] = Field(default_factory=dict)

    model_config = {"arbitrary_types_allowed": True}

    async def connect(self, client_id: int, websocket: WebSocket) -> None:
        await websocket.accept()
        self.active_connections[client_id] = websocket
        print("connected new client: ", client_id)  # noqa: T201

    def disconnect(self, client_id: int) -> None:
        del self.active_connections[client_id]

    async def broadcast(self, message: str) -> None:
        for connection in self.active_connections.values():
            await connection.send_text(message)
