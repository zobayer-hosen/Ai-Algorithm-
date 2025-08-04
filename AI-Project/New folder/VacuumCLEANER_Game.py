import pygame
import sys
import copy
from collections import deque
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

# BFS function to find nearest dirt of type A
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
            return path

        for dr, dc in DIRECTIONS:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != OBSTACLE:
                queue.append(((nr, nc), path + [(nr, nc)]))
    return None

# Main vacuum cleaning function
def clean_with_bfs(grid, start_pos, screen, cell_size):
    clock = pygame.time.Clock()
    current_pos = start_pos
    cleaned_grid = copy.deepcopy(grid)

    while True:
        path = bfs(cleaned_grid, current_pos, target_value=DIRT_A)
        if not path:
            break

        for step in path[1:]:
            current_pos = step
            draw_grid(screen, cleaned_grid, current_pos, cell_size)
            pygame.display.flip()
            time.sleep(0.2)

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
    pygame.display.set_caption("Vacuum Cleaner BFS Game")

    draw_grid(screen, grid, start_pos, cell_size)
    pygame.display.flip()
    time.sleep(1)

    cleaned = clean_with_bfs(grid, start_pos, screen, cell_size)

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
