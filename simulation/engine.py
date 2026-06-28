import asyncio
import time
from typing import Dict
from .robot import RobotState, update_robot
from backend.models.warehouse import get_or_create_warehouse
import redis
import json

class SimulationEngine:
    def __init__(self, num_robots: int = 100, hz: int = 2):
        self.hz = hz
        self.dt = 1.0 / hz
        self.warehouse = get_or_create_warehouse()
        self.robots: Dict[str, RobotState] = {}
        self.redis_client = redis.Redis(host='localhost', port=6379, db=0, decode_responses=True)
        self._init_robots(num_robots)
        
    def _init_robots(self, num_robots: int):
        import random
        random.seed(42) # Deterministic
        for i in range(num_robots):
            x = random.uniform(2, self.warehouse.width - 2)
            y = random.uniform(2, self.warehouse.height - 2)
            robot = RobotState(
                id=f"robot_{i}",
                type="AMR",
                x=x,
                y=y,
                theta=random.uniform(0, 2 * 3.1415),
                battery=random.uniform(80, 100),
                status="IDLE"
            )
            self.robots[robot.id] = robot
            
    def step(self):
        for robot_id, robot in self.robots.items():
            self.robots[robot_id] = update_robot(robot, self.dt)
            
        # Publish to Redis for WebSocket broadcast
        state_dict = {r.id: r.model_dump() for r in self.robots.values()}
        self.redis_client.set("fleet_state", json.dumps(state_dict))
        self.redis_client.publish("fleet_updates", json.dumps(state_dict))
        
    async def run(self):
        print(f"Starting simulation engine at {self.hz} Hz...")
        while True:
            start_time = time.time()
            self.step()
            elapsed = time.time() - start_time
            sleep_time = max(0, self.dt - elapsed)
            await asyncio.sleep(sleep_time)

if __name__ == "__main__":
    engine = SimulationEngine(10)
    asyncio.run(engine.run())
