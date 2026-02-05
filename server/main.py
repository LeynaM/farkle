from fastapi import FastAPI, WebSocket

from rooms.router import router as room_router
from websocket.websocket_manager import WebsocketManager

app = FastAPI()


app.include_router(room_router)

manager = WebsocketManager()
count = 0


@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket) -> None:
    global count  # noqa: PLW0603
    count += 1
    client_id = count
    await manager.connect(client_id, websocket)
    while True:
        data = await websocket.receive_text()
        await manager.broadcast(f"Client {client_id} said: {data}")
