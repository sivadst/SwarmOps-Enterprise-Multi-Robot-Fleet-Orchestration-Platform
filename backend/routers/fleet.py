from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from backend.models.database import get_db
import redis
import json

router = APIRouter(prefix="/fleet", tags=["fleet"])
redis_client = redis.Redis(host='localhost', port=6379, db=0, decode_responses=True)

@router.get("/state")
async def get_fleet_state():
    data = redis_client.get("fleet_state")
    if data:
        return json.loads(data)
    return {}

@router.post("/mission")
async def create_mission(robot_id: str, x: float, y: float):
    # In a real scenario we'd use the task allocator. Here we directly set a dummy path.
    # We will send a command to the simulation engine via Redis
    command = {
        "robot_id": robot_id,
        "action": "GOTO",
        "target": {"x": x, "y": y}
    }
    redis_client.publish("fleet_commands", json.dumps(command))
    return {"status": "Command sent", "command": command}
