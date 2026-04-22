print("---- A* Algorithm ----")

import heapq

graph = {}
heuristic = {}

n = int(input("Enter number of nodes: "))

for i in range(n):
    node = input("Enter node: ")
    edges = int(input(f"Enter number of neighbors for {node}: "))
    graph[node] = {}
    
    for j in range(edges):
        neighbor, cost = input("Enter neighbor and cost: ").split()
        graph[node][neighbor] = int(cost)

print("\nEnter heuristic values:")
for node in graph:
    heuristic[node] = int(input(f"{node}: "))

start = input("Enter start node: ")
goal = input("Enter goal node: ")

def astar(start, goal):
    pq = [(0, start)]
    cost = {start: 0}

    while pq:
        _, node = heapq.heappop(pq)

        if node == goal:
            print("Goal reached:", goal)
            return

        for neighbor in graph[node]:
            new_cost = cost[node] + graph[node][neighbor]
            if neighbor not in cost or new_cost < cost[neighbor]:
                cost[neighbor] = new_cost
                priority = new_cost + heuristic[neighbor]
                heapq.heappush(pq, (priority, neighbor))

astar(start, goal)