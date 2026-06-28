from typing import List, Dict, Tuple
from planning.astar import a_star

def detect_conflict(paths: Dict[str, List[Tuple[float, float]]]) -> bool:
    # A simplified continuous space conflict detection
    # Assuming standard robot radius and time steps
    robot_radius = 1.0
    
    max_len = max([len(p) for p in paths.values()] + [0])
    agents = list(paths.keys())
    
    for t in range(max_len):
        for i in range(len(agents)):
            for j in range(i + 1, len(agents)):
                a1, a2 = agents[i], agents[j]
                p1 = paths[a1]
                p2 = paths[a2]
                
                pos1 = p1[t] if t < len(p1) else p1[-1]
                pos2 = p2[t] if t < len(p2) else p2[-1]
                
                dist = ((pos1[0] - pos2[0])**2 + (pos1[1] - pos2[1])**2)**0.5
                if dist < 2 * robot_radius:
                    return True # Conflict detected
                    
    return False

def resolve_conflicts(paths: Dict[str, List[Tuple[float, float]]], obstacles: set, width: float, height: float):
    """
    Very basic priority-based conflict resolution (not full CBS).
    If a conflict is detected, replan the lower priority path (e.g. later in the list)
    treating the higher priority agent's path as dynamic obstacles.
    """
    agents = list(paths.keys())
    # Sort agents by priority (e.g., shortest path first or arbitrary)
    agents.sort(key=lambda a: len(paths[a]))
    
    resolved_paths = {}
    
    for i in range(len(agents)):
        agent = agents[i]
        path = paths[agent]
        
        # Check against already resolved paths
        conflict = False
        for t in range(len(path)):
            for r_agent, r_path in resolved_paths.items():
                r_pos = r_path[t] if t < len(r_path) else r_path[-1]
                pos = path[t]
                dist = ((pos[0] - r_pos[0])**2 + (pos[1] - r_pos[1])**2)**0.5
                if dist < 2.0:
                    conflict = True
                    break
            if conflict: break
            
        if conflict:
            # Need to replan.
            # Simplified: add resolved agent positions to obstacles temporarily
            temp_obstacles = set(obstacles)
            for r_agent, r_path in resolved_paths.items():
                for p in r_path:
                    temp_obstacles.add((round(p[0]), round(p[1])))
                    
            start = path[0]
            goal = path[-1]
            new_path = a_star(start, goal, temp_obstacles, width, height)
            if new_path:
                resolved_paths[agent] = new_path
            else:
                # If no path, just stop the robot (wait)
                resolved_paths[agent] = [start] * 10 + path
        else:
            resolved_paths[agent] = path
            
    return resolved_paths

