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

def dls(start, goal, limit):
    expanded = 0
    parent = {start: None}

    def rec(node, depth, on_path):
        nonlocal expanded
        expanded += 1

        if node == goal:
            return True
        if depth == limit:
            return False

        on_path.add(node)
        for nbr in neighbors8(*node):
            if nbr in on_path:
                continue
            if nbr not in parent:
                parent[nbr] = node
            if rec(nbr, depth + 1, on_path):
                return True
        on_path.remove(node)
        return False

    success = rec(start, 0, set())
    return (build_path(parent, goal) if success else None), expanded, success


def main():
    for lim in [4, 8]:
        print(f"DLS on grid (limit = {lim})")
        path, expanded, success = dls(START, GOAL, lim)
        print("Success:", success)
        print("Path:", path)
        print("Nodes expanded:", expanded)
        print()

    print("Comparison (limit 4 vs 8):")
    print("- If the limit is too small, DLS can fail even when a solution exists.")
    print("- A bigger limit increases the chance of success, but may expand more nodes.")
    print("- DLS is basically DFS with a depth cap, so it’s not guaranteed to find the shortest path.")


if __name__ == "__main__":
    main()
