from collections import deque

GRAPH = {
    "A": ["B"],
    "B": ["C", "D"],
    "C": ["E"],
    "D": ["F"],
    "E": [],
    "F": []
}

GRID = [
    [1, 0, 0, 0, 0, 0],
    [1, 1, 1, 1, 1, 1],
    [1, 0, 0, 1, 0, 0],
    [1, 0, 0, 0, 0, 0],
    [1, 0, 1, 1, 0, 0],
    [1, 0, 1, 0, 0, 0],
    [0, 1, 1, 0, 0, 0],
]

START = (6, 0)   # A
GOAL  = (3, 3)   # B


def build_path(parent, goal):
    if goal not in parent:
        return None
    path = []
    cur = goal
    while cur is not None:
        path.append(cur)
        cur = parent[cur]
    path.reverse()
    return path


def bfs_graph(start, goal):
    q = deque([start])
    parent = {start: None}
    expanded = 0

    while q:
        node = q.popleft()
        expanded += 1
        if node == goal:
            break
        for nbr in GRAPH[node]:
            if nbr not in parent:
                parent[nbr] = node
                q.append(nbr)

    return build_path(parent, goal), expanded


def dfs_graph(start, goal):
    stack = [start]
    parent = {start: None}
    expanded = 0

    while stack:
        node = stack.pop()
        expanded += 1
        if node == goal:
            break
        for nbr in reversed(GRAPH[node]):
            if nbr not in parent:
                parent[nbr] = node
                stack.append(nbr)

    return build_path(parent, goal), expanded


ROWS = len(GRID)
COLS = len(GRID[0])

def neighbors8(r, c):
    moves = [(-1,-1), (-1,0), (-1,1),
             (0,-1),          (0,1),
             (1,-1),  (1,0),  (1,1)]
    for dr, dc in moves:
        nr, nc = r + dr, c + dc
        if 0 <= nr < ROWS and 0 <= nc < COLS and GRID[nr][nc] == 0:
            yield (nr, nc)


def bfs_grid(start, goal):
    q = deque([start])
    parent = {start: None}
    expanded = 0

    while q:
        node = q.popleft()
        expanded += 1
        if node == goal:
            break
        for nbr in neighbors8(*node):
            if nbr not in parent:
                parent[nbr] = node
                q.append(nbr)

    return build_path(parent, goal), expanded


def dfs_grid(start, goal):
    stack = [start]
    parent = {start: None}
    expanded = 0

    while stack:
        node = stack.pop()
        expanded += 1
        if node == goal:
            break
        nbrs = list(neighbors8(*node))
        for nbr in reversed(nbrs):
            if nbr not in parent:
                parent[nbr] = node
                stack.append(nbr)

    return build_path(parent, goal), expanded


def main():
    print("Problem 1(a) BFS in graph: A -> E")
    path, expanded = bfs_graph("A", "E")
    print("Path:", path)
    print("Nodes expanded:", expanded)
    print()

    print("Problem 1(b) DFS in graph: A -> E")
    path, expanded = dfs_graph("A", "E")
    print("Path:", path)
    print("Nodes expanded:", expanded)
    print()

    print("Problem 1(c) BFS in grid: A -> B")
    path, expanded = bfs_grid(START, GOAL)
    print("Path:", path)
    print("Nodes expanded:", expanded)
    print()

    print("Problem 1(d) DFS in grid: A -> B")
    path, expanded = dfs_grid(START, GOAL)
    print("Path:", path)
    print("Nodes expanded:", expanded)
    print()

    print("Comparison (BFS vs DFS):")
    print("- BFS explores level by level and usually finds the shortest path (fewest steps).")
    print("- DFS goes deep first, so it can find a path fast but not always the shortest.")
   


if __name__ == "__main__":
    main()
