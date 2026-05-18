from __future__ import annotations

# Import Packages
from fastapi import APIRouter
from fastapi import WebSocket
from fastapi import WebSocketDisconnect


# Define Router
router = APIRouter()


# WebSocket Endpoint
@router.websocket("/")
async def ws_endpoint(ws: WebSocket) -> None:
    await ws.accept()
    print("[WS] Client Connected")

    try:
        while True:
            data = await ws.receive_text()
            print(f"Recieved: {data}")

            await ws.send_text(f"Echo: {data}")
    
    except WebSocketDisconnect:
        print("Client Disconnected")
