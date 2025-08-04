def hill_climbing(graph, start, goal, heuristic):
    current = start
    while current != goal:
        print("Current:", current)
        neighbors = graph[current]
        if not neighbors:
            break
        next_node = min(neighbors, key=lambda x: heuristic[x])
        if heuristic[next_node] >= heuristic[current]:
            break
        current = next_node
    print("Goal reached or local maximum:", current)

graph = {'A': ['B', 'C'], 'B': ['D'], 'C': ['E'], 'D': [], 'E': []}
heuristic = {
    'A': 5, 'B': 4, 'C': 6,
    'D': 1, 'E': 8
}
hill_climbing(graph, 'A', 'D', heuristic)