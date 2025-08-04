import pygame
import sys
import copy
from collections import deque
import heapq
import time

# Grid cell constants
EMPTY = 0
DIRT_A = 1  # Will be cleaned
DIRT_B = 2  # Ignored
OBSTACLE = -1

# Colors
COLORS = {
    EMPTY: (255, 255, 255),       # White
    DIRT_A: (200, 100, 100),      # Red-ish
    DIRT_B: (100, 200, 255),      # Blue
    OBSTACLE: (0, 0, 0),          # Black
    "AGENT": (0, 255, 0),         # Green
    "GRID": (200, 200, 200)       # Light gray
}

# Directions (up, down, left, right)
DIRECTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]

# Heuristic: Manhattan distance
def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

# A* function to find nearest DIRT_A
def astar(grid, start, target_value):
    rows, cols = len(grid), len(grid[0])

    # Find all dirt positions
    dirt_positions = [(r, c) for r in range(rows) for c in range(cols) if grid[r][c] == target_value]
    if not dirt_positions:
        return None

    # Choose closest dirt based on Manhattan distance (greedy target selection)
    target = min(dirt_positions, key=lambda d: heuristic(start, d))

    open_list = []
    heapq.heappush(open_list, (0 + heuristic(start, target), 0, start, [start]))
    visited = set()

    while open_list:
        f, g, current, path = heapq.heappop(open_list)
        if current in visited:
            continue
        visited.add(current)

        if current == target:
            return path

        r, c = current
        for dr, dc in DIRECTIONS:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != OBSTACLE:
                new_cost = g + 1
                heapq.heappush(open_list, (new_cost + heuristic((nr, nc), target), new_cost, (nr, nc), path + [(nr, nc)]))

    return None

# Main vacuum cleaning function using A*
def clean_with_astar(grid, start_pos, screen, cell_size):
    current_pos = start_pos
    cleaned_grid = copy.deepcopy(grid)

    while True:
        path = astar(cleaned_grid, current_pos, target_value=DIRT_A)
        if not path:
            break

        for step in path[1:]:
            current_pos = step
            draw_grid(screen, cleaned_grid, current_pos, cell_size)
            pygame.display.flip()
            time.sleep(0.5)

        # Clean if it's dirt type A
        if cleaned_grid[current_pos[0]][current_pos[1]] == DIRT_A:
            cleaned_grid[current_pos[0]][current_pos[1]] = EMPTY

    return cleaned_grid

# Draw the grid and agent
def draw_grid(screen, grid, agent_pos, cell_size):
    screen.fill((255, 255, 255))
    rows, cols = len(grid), len(grid[0])
    for r in range(rows):
        for c in range(cols):
            value = grid[r][c]
            color = COLORS[value]
            pygame.draw.rect(screen, color, pygame.Rect(
                c * cell_size, r * cell_size, cell_size, cell_size
            ))
            pygame.draw.rect(screen, COLORS["GRID"], pygame.Rect(
                c * cell_size, r * cell_size, cell_size, cell_size), 1)

    # Draw agent
    ar, ac = agent_pos
    pygame.draw.rect(screen, COLORS["AGENT"], pygame.Rect(
        ac * cell_size, ar * cell_size, cell_size, cell_size
    ))

# Initialize pygame and run the game
def run_game():
    pygame.init()
    grid = [
        [0,  1, -1, 2, 0],
        [0,  0,  1, 2, 0],
        [-1, 2,  0, 1, 1],
        [0,  0,  0, 1, 0],
        [1, -1, 0, 2, 0]
    ]
    start_pos = (0, 0)
    rows, cols = len(grid), len(grid[0])
    cell_size = 80
    screen_size = (cols * cell_size, rows * cell_size)
    screen = pygame.display.set_mode(screen_size)
    pygame.display.set_caption("Vacuum Cleaner A* Game")

    draw_grid(screen, grid, start_pos, cell_size)
    pygame.display.flip()
    time.sleep(1)

    cleaned = clean_with_astar(grid, start_pos, screen, cell_size)

    # Show final cleaned state
    draw_grid(screen, cleaned, start_pos, cell_size)
    pygame.display.flip()

    print("Cleaning completed! Press ESC or close window to exit.")
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT or (
                event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                pygame.quit()
                sys.exit()

run_game()
