import math
from pydantic import BaseModel
from typing import List, Tuple, Optional

class RobotState(BaseModel):
    id: str
    type: str # AMR, Forklift, Drone
    x: float
    y: float
    theta: float
    battery: float # 0 to 100
    status: str # IDLE, MOVING, CHARGING, ERROR
    path: List[Tuple[float, float]] = []
    current_target_index: int = 0
    mission_id: Optional[str] = None
    velocity: float = 1.0 # m/s

class FleetState(BaseModel):
    robots: List[RobotState]

def update_robot(robot: RobotState, dt: float) -> RobotState:
    if robot.status == "MOVING" and robot.path and robot.current_target_index < len(robot.path):
        target_x, target_y = robot.path[robot.current_target_index]
        dx = target_x - robot.x
        dy = target_y - robot.y
        dist = math.hypot(dx, dy)
        
        if dist < 0.1: # Reached waypoint
            robot.current_target_index += 1
            if robot.current_target_index >= len(robot.path):
                robot.status = "IDLE"
                robot.path = []
        else:
            # Move towards target
            robot.theta = math.atan2(dy, dx)
            move_dist = min(robot.velocity * dt, dist)
            robot.x += move_dist * math.cos(robot.theta)
            robot.y += move_dist * math.sin(robot.theta)
            robot.battery -= 0.01 * dt # Simple battery drain
            
    elif robot.status == "CHARGING":
        robot.battery = min(100.0, robot.battery + 2.0 * dt)
        if robot.battery >= 100.0:
            robot.status = "IDLE"

    return robot
