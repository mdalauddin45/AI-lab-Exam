def dfs_limit(graph, node, depth, visited):
    print(node, end=" ")
    visited.append(node)

    if depth == 0:   # Stop when depth limit is reached
        return

    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs_limit(graph, neighbor, depth - 1, visited)


def ids(graph, start, max_depth):
    for depth in range(max_depth + 1):
        print("\nDepth Level:", depth)
        visited = []
        dfs_limit(graph, start, depth, visited)
graph = {
    'S': ['A', 'B'],
    'A': ['C', 'D'],
    'B': ['E'],
    'C': [],
    'D': [],
    'E': []
}

ids(graph, 'S', 3)