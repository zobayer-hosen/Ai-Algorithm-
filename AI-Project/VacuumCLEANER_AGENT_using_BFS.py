from collections import deque
import copy

# Directions: Up, Down, Left, Right
DIRECTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]

def bfs(grid, start, target_value):
    rows, cols = len(grid), len(grid[0])
    visited = set()
    queue = deque()
    queue.append((start, [start]))

    while queue:
        (r, c), path = queue.popleft()
        if (r, c) in visited:
            continue
        visited.add((r, c))

        if grid[r][c] == target_value:
            return path  # Found target dirt

        for dr, dc in DIRECTIONS:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != -1:
                queue.append(((nr, nc), path + [(nr, nc)]))

    return None  # No target dirt found

def clean_selected_dirt(grid, start_pos, dirt_type_to_clean=1):
    path_taken = []
    current_pos = start_pos
    cleaned_grid = copy.deepcopy(grid)

    while True:
        path = bfs(cleaned_grid, current_pos, target_value=dirt_type_to_clean)
        if not path:
            break  # No more dirt of specified type
        for step in path[1:]:  # Skip current position
            current_pos = step
            path_taken.append(step)
        # Clean the dirt only if it matches the type to clean
        if cleaned_grid[current_pos[0]][current_pos[1]] == dirt_type_to_clean:
            cleaned_grid[current_pos[0]][current_pos[1]] = 0

    return path_taken, cleaned_grid
grid = [
    [0,  1, -1, 2],
    [0,  0,  1, 2],
    [-1, 2,  0, 1],
    [0,  0,  0, 1]
]

start = (0, 0)
dirt_type_to_clean = 1  # Only clean type 1 dirt

path, cleaned = clean_selected_dirt(grid, start, dirt_type_to_clean)

print("Path taken by vacuum cleaner:")
print(path)

print("\nFinal cleaned grid:")
for row in cleaned:
    print(row)
