def minimax(node, is_max, tree):

    if type(tree[node]) is int:
        return tree[node]

    if is_max:   # MAX player's turn
        best = -1000

        for child in tree[node]:
            value = minimax(child, False, tree)
            best = max(best, value)

        return best

    else:   # MIN player's turn
        best = 1000

        for child in tree[node]:
            value = minimax(child, True, tree)
            best = min(best, value)

        return best

tree = {
    'A': ['B', 'C'],   # MAX
    'B': ['D', 'E'],   # MIN
    'C': ['F', 'G'],   # MIN
    'D': 7,
    'E': 4,
    'F': 6,
    'G': 1
}
result = minimax('A', True, tree)
print("Best Value:", result)