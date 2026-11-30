import pygame

from settings import *
from player import Player
from world import create_world, draw_world


# Запуск Pygame
pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption(TITLE)

clock = pygame.time.Clock()

font = pygame.font.Font(None, 32)
big_font = pygame.font.Font(None, 65)


# Создание мира
walls, key_position, exit_position = create_world()

# Создание игрока
player = Player(60, 60)

# Положение ключа
key_rect = pygame.Rect(
    key_position[0] * TILE_SIZE + 12,
    key_position[1] * TILE_SIZE + 12,
    16, 16
)

# Положение выхода
exit_rect = pygame.Rect(
    exit_position[0] * TILE_SIZE,
    exit_position[1] * TILE_SIZE,
    TILE_SIZE, TILE_SIZE
)

has_key = False
game_state = "playing"

running = True


# Главный игровой цикл
while running:

    dt = clock.tick(FPS) / 1000

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                running = False

            if event.key == pygame.K_r:
                player = Player(60, 60)
                has_key = False
                game_state = "playing"

    if game_state == "playing":

        keys = pygame.key.get_pressed()

        player.move(keys, walls, dt)

        # Подбираем ключ
        if player.rect.colliderect(key_rect):
            has_key = True

        # Проверяем выход
        if player.rect.colliderect(exit_rect) and has_key:
            game_state = "won"

    # Рисуем карту
    draw_world(screen, walls)

    # Рисуем выход
    pygame.draw.rect(
        screen,
        (120, 70, 35),
        exit_rect
    )

    # Рисуем ключ
    if not has_key:

        pygame.draw.circle(
            screen,
            (255, 210, 50),
            key_rect.center,
            9
        )

    # Рисуем персонажа
    if game_state == "playing":
        player.draw(screen)

    # Эффект темноты и фонарика
    darkness = pygame.Surface(
        (WIDTH, HEIGHT),
        pygame.SRCALPHA
    )

    darkness.fill((0, 0, 0, 225))

    pygame.draw.circle(
        darkness,
        (0, 0, 0, 0),
        player.rect.center,
        145
    )

    screen.blit(darkness, (0, 0))

    # Интерфейс
    if has_key:
        message = "KEY: FOUND"
    else:
        message = "FIND THE KEY!"

    text = font.render(message, True, WHITE)
    screen.blit(text, (20, 15))

    # Победа
    if game_state == "won":

        screen.fill(BLACK)

        title = big_font.render(
            "YOU ESCAPED!",
            True,
            GREEN
        )

        restart = font.render(
            "Press R to play again",
            True,
            WHITE
        )

        screen.blit(
            title,
            title.get_rect(center=(WIDTH // 2, 250))
        )

        screen.blit(
            restart,
            restart.get_rect(center=(WIDTH // 2, 330))
        )

    pygame.display.flip()


pygame.quit()