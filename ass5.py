print("---- AO* Algorithm ----")

graph = {}
heuristic = {}

n = int(input("Enter number of nodes: "))

for i in range(n):
    node = input("Enter node: ")
    groups = int(input(f"Enter number of AND groups for {node}: "))
    graph[node] = []

    for j in range(groups):
        children = input("Enter children (space-separated): ").split()
        graph[node].append(children)

print("\nEnter heuristic values:")
for i in range(n):
    node = input("Node: ")
    value = int(input("Heuristic value: "))
    heuristic[node] = value

start = input("Enter start node: ")

def ao_star(node):
    if node not in graph or not graph[node]:
        return heuristic[node]

    min_cost = float('inf')

    for option in graph[node]:
        cost = sum(ao_star(child) for child in option)
        min_cost = min(min_cost, cost)

    return heuristic[node] + min_cost

print("AO* Result:", ao_star(start))