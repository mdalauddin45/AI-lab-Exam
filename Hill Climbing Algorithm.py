def hill_climbing(graph, heuristic, start):
    current = start
    while True:
        neighbors = graph[current]
        if not neighbors:   # No more moves
            break
        next_node = max(neighbors, key=lambda x: heuristic[x])
        if heuristic[next_node] <= heuristic[current]:
            break
        current = next_node
        print("Moved to:", current)
    return current
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['G'],
    'F': [],
    'G': [] }
heuristic = {
    'A': 1,
    'B': 3,
    'C': 2,
    'D': 4,
    'E': 6,
    'F': 5,
    'G': 10 }
final_node = hill_climbing(graph, heuristic, 'A')
print("Final Node Reached:", final_node)