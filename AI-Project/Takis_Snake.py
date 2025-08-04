import pygame
import random
import time

# pygame ইনিশিয়ালাইজেশন
pygame.init()

# স্ক্রিন সেটআপ
WIDTH, HEIGHT = 600, 400
GRID_SIZE = 10
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("SNAKE GAME ")

# কালার ডিফাইন
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
WHITE = (255, 255, 255)

# গেম ভেরিয়েবল
snake = [(WIDTH // 2, HEIGHT // 2)]
direction = "RIGHT"
food = (random.randint(0, (WIDTH-GRID_SIZE)//GRID_SIZE)*GRID_SIZE, 
        random.randint(0, (HEIGHT-GRID_SIZE)//GRID_SIZE)*GRID_SIZE)
score = 0
game_over = False
clock = pygame.time.Clock()
font = pygame.font.SysFont('kalpurush', 20)  # বাংলা ফন্ট সাপোর্ট

def draw_grid():
    """গ্রিড ড্রয়িং ফাংশন"""
    for x in range(0, WIDTH, GRID_SIZE):
        pygame.draw.line(screen, (50, 50, 50), (x, 0), (x, HEIGHT))
    for y in range(0, HEIGHT, GRID_SIZE):
        pygame.draw.line(screen, (50, 50, 50), (0, y), (WIDTH, y))

def show_score():
    """স্কোর দেখানোর ফাংশন"""
    score_text = font.render(f"স্কোর: {score}", True, WHITE)
    screen.blit(score_text, (10, 10))

def game_over_screen():
    """GAME OVER"""
    screen.fill(BLACK)
    game_over_text = font.render("GAME OVER !", True, WHITE)
    score_text = font.render(f"YOUR SCORE: {score}", True, WHITE)
    restart_text = font.render("PLAY AGAIN Press R ", True, WHITE)
    quit_text = font.render("EXIT Q ", True, WHITE)
    
    screen.blit(game_over_text, (WIDTH//2 - 50, HEIGHT//2 - 40))
    screen.blit(score_text, (WIDTH//2 - 70, HEIGHT//2))
    screen.blit(restart_text, (WIDTH//2 - 100, HEIGHT//2 + 40))
    screen.blit(quit_text, (WIDTH//2 - 80, HEIGHT//2 + 70))
    pygame.display.update()

# মেইন গেম লুপ
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
        
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and direction != "DOWN":
                direction = "UP"
            elif event.key == pygame.K_DOWN and direction != "UP":
                direction = "DOWN"
            elif event.key == pygame.K_LEFT and direction != "RIGHT":
                direction = "LEFT"
            elif event.key == pygame.K_RIGHT and direction != "LEFT":
                direction = "RIGHT"
            elif game_over and event.key == pygame.K_r:  # রিস্টার্ট
                snake = [(WIDTH // 2, HEIGHT // 2)]
                direction = "RIGHT"
                food = (random.randint(0, (WIDTH-GRID_SIZE)//GRID_SIZE)*GRID_SIZE, 
                        random.randint(0, (HEIGHT-GRID_SIZE)//GRID_SIZE)*GRID_SIZE)
                score = 0
                game_over = False
            elif game_over and event.key == pygame.K_q:  # কুইট
                pygame.quit()
                exit()
    
    if not game_over:
        # স্নেক মুভমেন্ট
        head_x, head_y = snake[0]
        if direction == "UP":
            new_head = (head_x, head_y - GRID_SIZE)
        elif direction == "DOWN":
            new_head = (head_x, head_y + GRID_SIZE)
        elif direction == "LEFT":
            new_head = (head_x - GRID_SIZE, head_y)
        elif direction == "RIGHT":
            new_head = (head_x + GRID_SIZE, head_y)
        
        # গেম ওভার চেক
        if (new_head in snake or 
            new_head[0] < 0 or new_head[0] >= WIDTH or 
            new_head[1] < 0 or new_head[1] >= HEIGHT):
            game_over = True
        
        snake.insert(0, new_head)
        
        # খাবার খাওয়া
        if snake[0] == food:
            score += 1
            food = (random.randint(0, (WIDTH-GRID_SIZE)//GRID_SIZE)*GRID_SIZE, 
                    random.randint(0, (HEIGHT-GRID_SIZE)//GRID_SIZE)*GRID_SIZE)
            # খাবার স্নেকের উপর না হয় তা নিশ্চিত করা
            while food in snake:
                food = (random.randint(0, (WIDTH-GRID_SIZE)//GRID_SIZE)*GRID_SIZE, 
                        random.randint(0, (HEIGHT-GRID_SIZE)//GRID_SIZE)*GRID_SIZE)
        else:
            snake.pop()
        
        # ড্রয়িং
        screen.fill(BLACK)
        draw_grid()
        for segment in snake:
            pygame.draw.rect(screen, GREEN, (segment[0], segment[1], GRID_SIZE, GRID_SIZE))
        pygame.draw.rect(screen, RED, (food[0], food[1], GRID_SIZE, GRID_SIZE))
        show_score()
        pygame.display.update()
        clock.tick(15)  # গেম স্পিড কন্ট্রোল
    else:
        game_over_screen()
