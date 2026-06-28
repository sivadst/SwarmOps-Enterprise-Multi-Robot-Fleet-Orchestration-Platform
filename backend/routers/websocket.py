from fastapi import APIRouter, WebSocket, WebSocketDisconnect
import asyncio
import redis.asyncio as redis
import json

router = APIRouter()

class ConnectionManager:
    def __init__(self):
        self.active_connections: list[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)

    async def broadcast(self, message: str):
        for connection in self.active_connections:
            try:
                await connection.send_text(message)
            except Exception:
                pass # Handle disconnected clients

manager = ConnectionManager()

@router.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    redis_client = redis.Redis(host='localhost', port=6379, db=0, decode_responses=True)
    pubsub = redis_client.pubsub()
    await pubsub.subscribe("fleet_updates")
    
    try:
        while True:
            # We use a small timeout to not block entirely, although pubsub.get_message can be non-blocking
            message = await pubsub.get_message(ignore_subscribe_messages=True, timeout=0.1)
            if message:
                await manager.broadcast(message['data'])
            await asyncio.sleep(0.01) # Small sleep to yield control
    except WebSocketDisconnect:
        manager.disconnect(websocket)
        await pubsub.unsubscribe("fleet_updates")
        await redis_client.close()
    except Exception as e:
        manager.disconnect(websocket)
        await pubsub.unsubscribe("fleet_updates")
        await redis_client.close()
