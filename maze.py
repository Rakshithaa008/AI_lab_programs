
from collections import deque

maze = [
    [0, 0, 1, 0, 0],
    [0, 0, 1, 0, 1],
    [1, 0, 0, 0, 0],
    [1, 1, 1, 0, 1],
    [0, 0, 0, 0, 0]
]

start = (0, 0)
goal = (4, 4)

rows = len(maze)
cols = len(maze[0])

moves = [(0, 1), (1, 0), (0, -1), (-1, 0)]

# BFS
def bfs():
    queue = deque([(start, [start])])
    visited = {start}

    while queue:
        pos, path = queue.popleft()

        if pos == goal:
            print("BFS Path:", path)
            print("BFS Cost:", len(path) - 1)
            return

        r, c = pos

        for dr, dc in moves:
            nr = r + dr
            nc = c + dc

            if (0 <= nr < rows and 0 <= nc < cols
                and maze[nr][nc] == 0
                and (nr, nc) not in visited):

                visited.add((nr, nc))
                queue.append(((nr, nc), path + [(nr, nc)]))

    print("BFS: No path found")


# DFS
def dfs():
    stack = [(start, [start])]
    visited = {start}

    while stack:
        pos, path = stack.pop()

        if pos == goal:
            print("DFS Path:", path)
            print("DFS Cost:", len(path) - 1)
            return

        r, c = pos

        for dr, dc in moves:
            nr = r + dr
            nc = c + dc

            if (0 <= nr < rows and 0 <= nc < cols
                and maze[nr][nc] == 0
                and (nr, nc) not in visited):

                visited.add((nr, nc))
                stack.append(((nr, nc), path + [(nr, nc)]))

    print("DFS: No path found")


print("Breadth First Search")
bfs()

print("\nDepth First Search")
dfs()
