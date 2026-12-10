
import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Screen size
WIDTH = 600
HEIGHT = 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

# Colors
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
WHITE = (255, 255, 255)

# Game settings
BLOCK = 20
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 25)

# Snake
snake = [[100, 100], [80, 100], [60, 100]]
dx = BLOCK
dy = 0

# Food
food = [
    random.randrange(0, WIDTH, BLOCK),
    random.randrange(0, HEIGHT, BLOCK)
]

score = 0
game_over = False

# Main game loop
while not game_over:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and dy == 0:
                dx, dy = 0, -BLOCK
            elif event.key == pygame.K_DOWN and dy == 0:
                dx, dy = 0, BLOCK
            elif event.key == pygame.K_LEFT and dx == 0:
                dx, dy = -BLOCK, 0
            elif event.key == pygame.K_RIGHT and dx == 0:
                dx, dy = BLOCK, 0

    # Move snake
    head = [snake[0][0] + dx, snake[0][1] + dy]
    snake.insert(0, head)

    # Eat food
    if head == food:
        score += 1
        while True:
            food = [
                random.randrange(0, WIDTH, BLOCK),
                random.randrange(0, HEIGHT, BLOCK)
            ]
            if food not in snake:
                break
    else:
        snake.pop()

    # Check collision
    if (head[0] < 0 or head[0] >= WIDTH or
        head[1] < 0 or head[1] >= HEIGHT or
        head in snake[1:]):
        game_over = True

    # Draw background
    screen.fill(BLACK)

    # Draw snake
    for part in snake:
        pygame.draw.rect(
            screen, GREEN,
            (part[0], part[1], BLOCK, BLOCK)
        )

    # Draw food
    pygame.draw.rect(
        screen, RED,
        (food[0], food[1], BLOCK, BLOCK)
    )

    # Show score
    score_text = font.render(
        "Score: " + str(score), True, WHITE
    )
    screen.blit(score_text, (10, 10))

    pygame.display.update()
    clock.tick(10)

# Game over screen
screen.fill(BLACK)
message = font.render("GAME OVER!", True, RED)
final_score = font.render(
    "Your Score: " + str(score), True, WHITE
)

screen.blit(message, (220, 150))
screen.blit(final_score, (220, 190))
pygame.display.update()

pygame.time.wait(3000)
pygame.quit()
sys.exit()
