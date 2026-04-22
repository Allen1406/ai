print("---- Block World Problem ----")

start = input("Enter start state (space-separated): ").split()
goal = input("Enter goal state (space-separated): ").split()

print("\nSteps to reach goal:")

for i in range(len(start)):
    if start[i] != goal[i]:
        print(f"Move {start[i]} to position {goal.index(start[i])}")