def greedy_best_first(graph, heuristic, start, goal):
    open_list = [start]
    parent = {start: None}

    while open_list:
        # Pick node with smallest heuristic value
        current = min(open_list, key=lambda x: heuristic[x])
        open_list.remove(current)

        print(current, end=" ")

        if current == goal:
            # Reconstruct Path
            path = []
            while current:
                path.append(current)
                current = parent[current]
            return "\nPath: " + str(path[::-1])

        for neighbor in graph[current]:
            if neighbor not in parent:
                open_list.append(neighbor)
                parent[neighbor] = current

graph = {
    'S': ['A', 'B'],
    'A': ['C', 'D'],
    'B': ['E'],
    'C': [],
    'D': [],
    'E': ['G'],
    'G': []
}
heuristic = {
    'S': 6,
    'A': 4,
    'B': 5,
    'C': 3,
    'D': 2,
    'E': 1,
    'G': 0
}
result = greedy_best_first(graph, heuristic, 'S', 'G')
print(result)