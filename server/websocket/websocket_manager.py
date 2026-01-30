from fastapi import WebSocket


class WebsocketManager:
    def __init__(self) -> None:
        self.active_connections: dict[int, WebSocket] = {}

    async def connect(self, client_id: int, websocket: WebSocket) -> None:
        await websocket.accept()
        self.active_connections[client_id] = websocket
        print("connected new client: ", client_id)  # noqa: T201

    def disconnect(self, client_id: int) -> None:
        del self.active_connections[client_id]

    async def broadcast(self, message: str) -> None:
        for connection in self.active_connections.values():
            await connection.send_text(message)
