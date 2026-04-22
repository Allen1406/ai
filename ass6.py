print("---- Minimax with Alpha-Beta Pruning ----")

def minimax(depth, node, maximizing, values, alpha, beta, max_depth):
    if depth == max_depth:
        return values[node]

    if maximizing:
        max_eval = -float('inf')
        for i in range(2):
            val = minimax(depth + 1, node * 2 + i, False, values, alpha, beta, max_depth)
            max_eval = max(max_eval, val)
            alpha = max(alpha, val)
            if beta <= alpha:
                break
        return max_eval
    else:
        min_eval = float('inf')
        for i in range(2):
            val = minimax(depth + 1, node * 2 + i, True, values, alpha, beta, max_depth)
            min_eval = min(min_eval, val)
            beta = min(beta, val)
            if beta <= alpha:
                break
        return min_eval

depth = int(input("Enter tree depth: "))
values = list(map(int, input("Enter leaf node values: ").split()))

result = minimax(0, 0, True, values, -1000, 1000, depth)
print("Optimal Value:", result)