import math
import random
from typing import List, Tuple, Set

class RRTNode:
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y
        self.parent = None
        self.cost = 0.0

def rrt_star(start: Tuple[float, float], goal: Tuple[float, float], obstacles: Set[Tuple[float, float]], width: float, height: float, max_iter: int = 1000, step_size: float = 1.0, radius: float = 2.0) -> List[Tuple[float, float]]:
    # Simplified RRT* algorithm
    nodes = [RRTNode(start[0], start[1])]
    goal_node = RRTNode(goal[0], goal[1])
    
    def dist(n1, n2):
        return math.hypot(n1.x - n2.x, n1.y - n2.y)
        
    def get_nearest(nodes, target):
        return min(nodes, key=lambda n: dist(n, target))
        
    def collision_free(n1, n2):
        # Basic collision check (just check points for now)
        steps = int(dist(n1, n2) / 0.5)
        for i in range(1, steps):
            x = n1.x + (n2.x - n1.x) * i / steps
            y = n1.y + (n2.y - n1.y) * i / steps
            if (round(x), round(y)) in obstacles:
                return False
        return True

    for _ in range(max_iter):
        if random.random() < 0.1:
            rand_node = goal_node
        else:
            rand_node = RRTNode(random.uniform(0, width), random.uniform(0, height))
            
        nearest = get_nearest(nodes, rand_node)
        
        # Steer
        theta = math.atan2(rand_node.y - nearest.y, rand_node.x - nearest.x)
        new_node = RRTNode(nearest.x + step_size * math.cos(theta), nearest.y + step_size * math.sin(theta))
        
        if 0 <= new_node.x <= width and 0 <= new_node.y <= height and collision_free(nearest, new_node):
            # Find neighbors within radius
            neighbors = [n for n in nodes if dist(n, new_node) < radius and collision_free(n, new_node)]
            
            # Choose best parent
            best_parent = nearest
            min_cost = nearest.cost + dist(nearest, new_node)
            
            for neighbor in neighbors:
                cost = neighbor.cost + dist(neighbor, new_node)
                if cost < min_cost:
                    best_parent = neighbor
                    min_cost = cost
                    
            new_node.parent = best_parent
            new_node.cost = min_cost
            nodes.append(new_node)
            
            # Rewire
            for neighbor in neighbors:
                cost = new_node.cost + dist(new_node, neighbor)
                if cost < neighbor.cost:
                    neighbor.parent = new_node
                    neighbor.cost = cost
                    
            if dist(new_node, goal_node) < step_size:
                goal_node.parent = new_node
                nodes.append(goal_node)
                break
                
    if goal_node.parent is None:
        return []
        
    path = []
    curr = goal_node
    while curr is not None:
        path.append((curr.x, curr.y))
        curr = curr.parent
    path.reverse()
    return path

if __name__ == "__main__":
    path = rrt_star((0, 0), (5, 5), set([(2, 2), (2, 3), (2, 4)]), 10, 10, max_iter=500)
    print("RRT* Path length:", len(path))
