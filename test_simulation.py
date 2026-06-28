import asyncio
from simulation.engine import SimulationEngine
from backend.models.warehouse import get_or_create_warehouse
import redis
import json
import threading
import time

def run_engine():
    engine = SimulationEngine(num_robots=10, hz=2)
    asyncio.run(engine.run())

if __name__ == "__main__":
    t = threading.Thread(target=run_engine, daemon=True)
    t.start()
    
    time.sleep(2) # let it run a bit
    
    redis_client = redis.Redis(host='localhost', port=6379, db=0, decode_responses=True)
    data = redis_client.get("fleet_state")
    state = json.loads(data)
    print("Simulated robots:", len(state))
    print("Robot 0 state:", state['robot_0'])
