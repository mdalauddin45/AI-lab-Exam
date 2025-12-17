def alpha_beta(node, is_max, tree, alpha, beta):
    if type(tree[node]) is int:
        return tree[node]
    if is_max:   # MAX
        best = -1000
        for child in tree[node]:
            val = alpha_beta(child, False, tree, alpha, beta)
            best = max(best, val)
            alpha = max(alpha, best)

            if beta <= alpha:
                break
        return best
    else:   # MIN
        best = 1000
        for child in tree[node]:
            val = alpha_beta(child, True, tree, alpha, beta)
            best = min(best, val)
            beta = min(beta, best)

            if beta <= alpha:
                break
        return best
tree = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F', 'G'],
    'D': 3,
    'E': 5,
    'F': 2,
    'G': 9
}
result = alpha_beta('A', True, tree, -1000, 1000)
print("Best Value:", result)