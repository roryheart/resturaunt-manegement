import pygame
import random

# Initialize pygame
pygame.init()

# Screen
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Invader - Part 1")

# Colors
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

# Clock
clock = pygame.time.Clock()

# Player
player = pygame.Rect(370, 500, 50, 50)

# Enemies
enemies = []
for _ in range(7):
    enemy = pygame.Rect(
        random.randint(0, WIDTH - 40),
        random.randint(0, HEIGHT - 300),
        40,
        40
    )
    enemies.append(enemy)

# Score
score = 0
font = pygame.font.Font(None, 36)

# Game loop
running = True
while running:
    screen.fill(WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Draw player
    pygame.draw.rect(screen, BLUE, player)

    # Draw enemies
    for enemy in enemies:
        pygame.draw.rect(screen, RED, enemy)

        # Collision detection
        if player.colliderect(enemy):
            score += 1
            enemy.x = random.randint(0, WIDTH - 40)
            enemy.y = random.randint(0, HEIGHT - 300)

    # Display score
    score_text = font.render(f"Score: {score}", True, (0, 0, 0))
    screen.blit(score_text, (10, 10))

    pygame.display.update()
    clock.tick(60)

pygame.quit()
