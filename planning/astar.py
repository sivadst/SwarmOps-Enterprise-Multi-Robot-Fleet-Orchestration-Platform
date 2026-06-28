import heapq
import math
from typing import List, Tuple, Dict, Set

def heuristic(a: Tuple[float, float], b: Tuple[float, float]) -> float:
    # Manhattan distance for grid-like movement or Euclidean for continuous
    # We will use Euclidean as a baseline
    return math.hypot(a[0] - b[0], a[1] - b[1])

def a_star(start: Tuple[float, float], goal: Tuple[float, float], obstacles: Set[Tuple[float, float]], width: float, height: float, grid_size: float = 1.0) -> List[Tuple[float, float]]:
    # Simple grid-based A*
    
    def get_neighbors(pos):
        x, y = pos
        neighbors = []
        for dx, dy in [(0, grid_size), (0, -grid_size), (grid_size, 0), (-grid_size, 0), 
                       (grid_size, grid_size), (-grid_size, -grid_size), (grid_size, -grid_size), (-grid_size, grid_size)]:
            nx, ny = x + dx, y + dy
            if 0 <= nx <= width and 0 <= ny <= height:
                # Basic obstacle check (rounded to nearest grid point)
                if (round(nx), round(ny)) not in obstacles:
                    neighbors.append((nx, ny))
        return neighbors

    open_set = []
    heapq.heappush(open_set, (0, start))
    came_from = {}
    g_score = {start: 0}
    f_score = {start: heuristic(start, goal)}

    while open_set:
        current = heapq.heappop(open_set)[1]

        if math.hypot(current[0] - goal[0], current[1] - goal[1]) < grid_size:
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.append(start)
            path.reverse()
            return path

        for neighbor in get_neighbors(current):
            # Cost is distance
            tentative_g_score = g_score[current] + math.hypot(neighbor[0]-current[0], neighbor[1]-current[1])
            if neighbor not in g_score or tentative_g_score < g_score[neighbor]:
                came_from[neighbor] = current
                g_score[neighbor] = tentative_g_score
                f_score[neighbor] = tentative_g_score + heuristic(neighbor, goal)
                # Just push it (might end up with duplicates in heap, but it's fine for simple A*)
                heapq.heappush(open_set, (f_score[neighbor], neighbor))

    return [] # No path found

if __name__ == "__main__":
    path = a_star((0, 0), (5, 5), set([(2, 2), (2, 3), (2, 4)]), 10, 10)
    print("Path:", path)
