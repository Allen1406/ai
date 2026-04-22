print("---- Robot Obstacle Traversal ----")

import heapq

rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))

grid = []

print("Enter grid (0 = free, 1 = obstacle):")
for i in range(rows):
    grid.append(list(map(int, input().split())))

start = tuple(map(int, input("Enter start position (row col): ").split()))
goal = tuple(map(int, input("Enter goal position (row col): ").split()))

def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def astar_grid(start, goal):
    pq = [(0, start)]
    visited = set()

    while pq:
        _, (x, y) = heapq.heappop(pq)

        if (x, y) == goal:
            print("Goal reached:", goal)
            return

        for dx, dy in [(0,1),(1,0),(0,-1),(-1,0)]:
            nx, ny = x + dx, y + dy

            if 0 <= nx < rows and 0 <= ny < cols and grid[nx][ny] == 0:
                if (nx, ny) not in visited:
                    visited.add((nx, ny))
                    heapq.heappush(pq, (heuristic((nx, ny), goal), (nx, ny)))

astar_grid(start, goal)