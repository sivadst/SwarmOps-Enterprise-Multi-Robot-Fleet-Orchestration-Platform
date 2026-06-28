# Consensus-Based Bundle Algorithm (CBBA) simplified implementation
from typing import List, Dict, Tuple
import math

def distance(r_pos: Tuple[float, float], t_pos: Tuple[float, float]) -> float:
    return math.hypot(r_pos[0] - t_pos[0], r_pos[1] - t_pos[1])

def allocate_tasks_cbba(robots: List[Dict], tasks: List[Dict], max_tasks_per_robot: int = 1) -> Dict[str, List[str]]:
    """
    Very simplified CBBA logic: 
    Each robot bids on tasks based on distance.
    Resolves conflicts by assigning to highest bidder (lowest distance).
    """
    allocations = {r['id']: [] for r in robots}
    available_tasks = {t['id']: t for t in tasks}
    
    while available_tasks:
        bids = []
        for r in robots:
            if len(allocations[r['id']]) >= max_tasks_per_robot:
                continue
            
            # Simple heuristic: bid on closest task
            best_task = None
            best_dist = float('inf')
            
            for tid, t in available_tasks.items():
                d = distance((r['x'], r['y']), (t['x'], t['y']))
                if d < best_dist:
                    best_dist = d
                    best_task = tid
                    
            if best_task:
                # Bid value is inversely proportional to distance
                bids.append((r['id'], best_task, 1.0 / (best_dist + 0.001)))
                
        if not bids:
            break
            
        # Resolve bids (highest bid wins)
        # Sort bids descending
        bids.sort(key=lambda x: x[2], reverse=True)
        
        # Assign
        assigned_tasks = set()
        for r_id, t_id, _ in bids:
            if t_id not in assigned_tasks and t_id in available_tasks:
                allocations[r_id].append(t_id)
                assigned_tasks.add(t_id)
                del available_tasks[t_id]
                
    return allocations

if __name__ == "__main__":
    robots = [{'id': 'r1', 'x': 0, 'y': 0}, {'id': 'r2', 'x': 10, 'y': 10}]
    tasks = [{'id': 't1', 'x': 1, 'y': 1}, {'id': 't2', 'x': 9, 'y': 9}, {'id': 't3', 'x': 5, 'y': 5}]
    print(allocate_tasks_cbba(robots, tasks, max_tasks_per_robot=2))
