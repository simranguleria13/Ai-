import time
from collections import deque
from utils import manhattan_distance, PriorityQueue
from state import PuzzleState

def solve_bfs(start_state):
    """
    Solve the 8-puzzle using Breadth-First Search.
    Returns: (path_length, nodes_expanded, time_taken, solution_path)
    """
    start_time = time.time()
    goal_state = (1, 2, 3, 4, 5, 6, 7, 8, 0)
    start = PuzzleState(start_state)
    if start.is_goal(goal_state):
        return 0, 0, time.time() - start_time, []

    queue = deque([start])
    visited = set([start])
    nodes_expanded = 0

    while queue:
        current = queue.popleft()
        nodes_expanded += 1

        for neighbor in current.get_neighbors():
            if neighbor not in visited:
                visited.add(neighbor)
                if neighbor.is_goal(goal_state):
                    # Reconstruct path
                    path = []
                    node = neighbor
                    while node.parent:
                        path.append(node.move)
                        node = node.parent
                    path.reverse()
                    return len(path), nodes_expanded, time.time() - start_time, path
                queue.append(neighbor)

    return None, nodes_expanded, time.time() - start_time, None  # No solution found

def solve_a_star(start_state):
    """
    Solve the 8-puzzle using A* Search with Manhattan distance heuristic.
    Returns: (path_length, nodes_expanded, time_taken, solution_path)
    """
    start_time = time.time()
    goal_state = (1, 2, 3, 4, 5, 6, 7, 8, 0)
    start = PuzzleState(start_state)
    if start.is_goal(goal_state):
        return 0, 0, time.time() - start_time, []

    frontier = PriorityQueue()
    frontier.put(start, manhattan_distance(start.board, goal_state))
    came_from = {start: None}
    cost_so_far = {start: 0}
    nodes_expanded = 0

    while not frontier.empty():
        current = frontier.get()
        nodes_expanded += 1

        if current.is_goal(goal_state):
            # Reconstruct path
            path = []
            node = current
            while came_from[node]:
                path.append(node.move)
                node = came_from[node]
            path.reverse()
            return len(path), nodes_expanded, time.time() - start_time, path

        for neighbor in current.get_neighbors():
            new_cost = cost_so_far[current] + 1
            if neighbor not in cost_so_far or new_cost < cost_so_far[neighbor]:
                cost_so_far[neighbor] = new_cost
                priority = new_cost + manhattan_distance(neighbor.board, goal_state)
                frontier.put(neighbor, priority)
                came_from[neighbor] = current

    return None, nodes_expanded, time.time() - start_time, None  # No solution found