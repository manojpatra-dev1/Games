import pygame
import random
import sys

pygame.init()

# ==========================
# SCREEN
# ==========================
WIDTH, HEIGHT = 400, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Modern Car Racing Game")

clock = pygame.time.Clock()

# ==========================
# COLORS
# ==========================
WHITE = (255, 255, 255)
BLACK = (20, 20, 20)
GRAY = (60, 60, 60)
BLUE = (0, 120, 255)
RED = (255, 60, 60)
GREEN = (0, 220, 0)
YELLOW = (255, 220, 0)
CYAN = (0, 255, 255)

# ==========================
# FONTS
# ==========================
font = pygame.font.SysFont("Segoe UI", 24)
big_font = pygame.font.SysFont("Segoe UI", 55, bold=True)

# ==========================
# ROAD
# ==========================
lane_lines = []
for y in range(-40, HEIGHT, 80):
    lane_lines.append(y)

road_speed = 6

# ==========================
# PLAYER
# ==========================
player_width = 50
player_height = 100

player_x = WIDTH // 2 - player_width // 2
player_y = HEIGHT - 130

player_speed = 6

# ==========================
# GAME STATS
# ==========================
score = 0
level = 1
health = 100
coins = 0
nitro = 100

paused = False

# ==========================
# ENEMIES
# ==========================
enemy_width = 50
enemy_height = 100
enemy_speed = 5

enemies = []

for _ in range(3):
    enemies.append(
        {
            "x": random.randint(40, WIDTH - enemy_width - 40),
            "y": random.randint(-700, -100)
        }
    )

# ==========================
# COIN
# ==========================
coin_x = random.randint(50, WIDTH - 50)
coin_y = -100
coin_speed = 5

# ==========================
# FUNCTIONS
# ==========================
def draw_road():
    screen.fill(GRAY)

    pygame.draw.line(screen, WHITE, (30, 0), (30, HEIGHT), 5)
    pygame.draw.line(screen, WHITE, (WIDTH - 30, 0), (WIDTH - 30, HEIGHT), 5)

    for y in lane_lines:
        pygame.draw.rect(screen, WHITE, (WIDTH // 2 - 5, y, 10, 40))


def draw_player():
    pygame.draw.rect(
        screen,
        BLUE,
        (player_x, player_y, player_width, player_height),
        border_radius=8
    )

    pygame.draw.rect(
        screen,
        BLACK,
        (player_x + 10, player_y + 10, 30, 25),
        border_radius=4
    )


def draw_enemies():
    for enemy in enemies:

        pygame.draw.rect(
            screen,
            RED,
            (enemy["x"], enemy["y"], enemy_width, enemy_height),
            border_radius=8
        )

        pygame.draw.rect(
            screen,
            BLACK,
            (enemy["x"] + 10, enemy["y"] + 10, 30, 25),
            border_radius=4
        )


def draw_coin():
    pygame.draw.circle(
        screen,
        YELLOW,
        (int(coin_x), int(coin_y)),
        12
    )


def show_info():
    pygame.draw.rect(screen, BLACK, (0, 0, WIDTH, 80))

    score_text = font.render(
        f"Score: {score}",
        True,
        WHITE
    )

    level_text = font.render(
        f"Level: {level}",
        True,
        WHITE
    )

    coin_text = font.render(
        f"Coins: {coins}",
        True,
        YELLOW
    )

    speed_text = font.render(
        f"Speed: {enemy_speed}",
        True,
        CYAN
    )

    nitro_text = font.render(
        f"Nitro: {int(nitro)}%",
        True,
        CYAN
    )

    screen.blit(score_text, (10, 10))
    screen.blit(level_text, (150, 10))
    screen.blit(coin_text, (280, 10))

    screen.blit(speed_text, (10, 45))
    screen.blit(nitro_text, (150, 45))

    pygame.draw.rect(screen, RED, (280, 50, 100, 15))
    pygame.draw.rect(screen, GREEN, (280, 50, health, 15))


def game_over():
    screen.fill(BLACK)

    text = big_font.render(
        "GAME OVER",
        True,
        RED
    )

    score_text = font.render(
        f"Final Score: {score}",
        True,
        WHITE
    )

    coin_text = font.render(
        f"Coins Collected: {coins}",
        True,
        YELLOW
    )

    screen.blit(text, (50, 250))
    screen.blit(score_text, (120, 340))
    screen.blit(coin_text, (105, 380))

    pygame.display.update()

    pygame.time.delay(3000)

    pygame.quit()
    sys.exit()


# ==========================
# MAIN LOOP
# ==========================
while True:

    clock.tick(60)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                paused = not paused

    if paused:
        pause_text = big_font.render(
            "PAUSED",
            True,
            YELLOW
        )

        screen.blit(pause_text, (95, 320))
        pygame.display.update()
        continue

    # ==========================
    # PLAYER MOVEMENT + NITRO
    # ==========================
    keys = pygame.key.get_pressed()

    current_speed = player_speed

    if keys[pygame.K_LSHIFT] and nitro > 0:
        current_speed = 12
        nitro -= 0.5
    else:
        nitro = min(100, nitro + 0.2)

    if keys[pygame.K_LEFT] and player_x > 35:
        player_x -= current_speed

    if keys[pygame.K_RIGHT] and player_x < WIDTH - player_width - 35:
        player_x += current_speed

    # ==========================
    # ROAD MOVEMENT
    # ==========================
    for i in range(len(lane_lines)):

        lane_lines[i] += road_speed

        if lane_lines[i] > HEIGHT:
            lane_lines[i] = -40

    # ==========================
    # PLAYER RECT
    # ==========================
    player_rect = pygame.Rect(
        player_x,
        player_y,
        player_width,
        player_height
    )

    # ==========================
    # ENEMIES
    # ==========================
    for enemy in enemies:

        enemy["y"] += enemy_speed

        if enemy["y"] > HEIGHT:

            enemy["y"] = random.randint(-700, -100)

            enemy["x"] = random.randint(
                40,
                WIDTH - enemy_width - 40
            )

            score += 1

            if score % 5 == 0:
                level += 1
                enemy_speed += 1

        enemy_rect = pygame.Rect(
            enemy["x"],
            enemy["y"],
            enemy_width,
            enemy_height
        )

        if player_rect.colliderect(enemy_rect):

            health -= 20

            enemy["y"] = random.randint(-700, -100)

            if health <= 0:
                game_over()

    # ==========================
    # COIN
    # ==========================
    coin_y += coin_speed

    if coin_y > HEIGHT:
        coin_y = -100
        coin_x = random.randint(50, WIDTH - 50)

    coin_rect = pygame.Rect(
        coin_x - 12,
        coin_y - 12,
        24,
        24
    )

    if player_rect.colliderect(coin_rect):
        coins += 1

        coin_y = -100
        coin_x = random.randint(50, WIDTH - 50)

    # ==========================
    # DRAW
    # ==========================
    draw_road()
    draw_player()
    draw_enemies()
    draw_coin()
    show_info()

    pygame.display.update()