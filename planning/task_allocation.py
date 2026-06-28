import numpy as np
from scipy.optimize import linear_sum_assignment
from typing import List, Dict, Tuple
import math

def distance(r_pos: Tuple[float, float], t_pos: Tuple[float, float]) -> float:
    return math.hypot(r_pos[0] - t_pos[0], r_pos[1] - t_pos[1])

def allocate_tasks_hungarian(robots: List[Dict], tasks: List[Dict]) -> Dict[str, str]:
    """
    Allocate tasks using the Hungarian algorithm (linear_sum_assignment).
    robots: list of dicts with 'id', 'x', 'y'
    tasks: list of dicts with 'id', 'x', 'y'
    Returns dict mapping robot_id -> task_id
    """
    n_robots = len(robots)
    n_tasks = len(tasks)
    
    if n_robots == 0 or n_tasks == 0:
        return {}
        
    cost_matrix = np.zeros((n_robots, n_tasks))
    
    for i, r in enumerate(robots):
        for j, t in enumerate(tasks):
            cost_matrix[i, j] = distance((r['x'], r['y']), (t['x'], t['y']))
            
    row_ind, col_ind = linear_sum_assignment(cost_matrix)
    
    allocation = {}
    for i, j in zip(row_ind, col_ind):
        allocation[robots[i]['id']] = tasks[j]['id']
        
    return allocation

if __name__ == "__main__":
    robots = [{'id': 'r1', 'x': 0, 'y': 0}, {'id': 'r2', 'x': 10, 'y': 10}]
    tasks = [{'id': 't1', 'x': 1, 'y': 1}, {'id': 't2', 'x': 9, 'y': 9}]
    print(allocate_tasks_hungarian(robots, tasks))
