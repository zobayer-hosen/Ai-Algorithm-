from collections import deque

def bfs_shortest_path(grid, start, goal):

    rows, cols = len(grid), len(grid[0]) 

    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]  

    queue = deque([(*start, 0)])  
    visited = set()

    visited.add(start)

    while queue:

        row, col, dist = queue.popleft() 
        if (row, col) == goal:

            return dist  

        for dr, dc in directions: 
            r, c = row + dr, col + dc 

            if 0 <= r < rows and 0 <= c < cols and grid[r][c] == 0 and (r, c) not in visited:

                visited.add((r, c))

                queue.append((r, c, dist + 1))

    return -1  


grid = [

    [0, 0, 1, 0],

    [1, 0, 1, 0],

    [0, 0, 0, 0],

    [0, 1, 1, 0]
]

start = (0, 0)  # Starting position

goal = (3, 3)  # Goal position

shortest_path_length = bfs_shortest_path(grid, start, goal)

print("Shortest Path Length:", shortest_path_length)  