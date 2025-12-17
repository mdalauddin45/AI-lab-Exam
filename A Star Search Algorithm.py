def a_star(graph, heuristic, start, goal):
    open_list = [(start, 0)]   # (node, cost)
    parent = {start: None}

    while open_list:
        # Pick node with lowest f = g + h
        current, g = min(open_list, key=lambda x: x[1] + heuristic[x[0]])
        open_list.remove((current, g))

        if current == goal:
            path = []
            while current:
                path.append(current)
                current = parent[current]
            return path[::-1]

        for neighbor, cost in graph[current]:
            open_list.append((neighbor, g + cost))
            parent[neighbor] = current
graph = {
    'A': [('B', 1), ('C', 3)],
    'B': [('D', 3), ('E', 1)],
    'C': [('F', 5)],
    'D': [],
    'E': [('F', 2)],
    'F': []
}
heuristic = {
    'A': 6,
    'B': 4,
    'C': 5,
    'D': 3,
    'E': 2,
    'F': 0
}
path = a_star(graph, heuristic, 'A', 'F')
print("Shortest Path:", path)