from fastapi import FastAPI, WebSocket

from websocket.websocket_manager import WebsocketManager

app = FastAPI()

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
