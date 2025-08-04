from queue import PriorityQueue

def a_star_search(graph, start, goal, heuristic):
    open_set = PriorityQueue()
    open_set.put((0, start))
    g_score = {start: 0}
    while not open_set.empty():
        _, current = open_set.get()
        print("Visited:", current)
        if current == goal:
            break
        for neighbor, cost in graph[current]:
            tentative_g = g_score[current] + cost
            if neighbor not in g_score or tentative_g < g_score[neighbor]:
                g_score[neighbor] = tentative_g
                f_score = tentative_g + heuristic[neighbor]
                open_set.put((f_score, neighbor))

graph = {
    'A': [('B', 1), ('C', 4)], 'B': [('D', 2), ('E', 5)], 'C': [('F', 3)],
    'D': [], 'E': [], 'F': []
}
heuristic = {
    'A': 7, 'B': 6, 'C': 2,
    'D': 1, 'E': 4, 'F': 0
}
a_star_search(graph, 'A', 'F', heuristic)