import pygame
from settings import TILE_SIZE

MAP = [
    "####################",
    "#.................  @",
    "#...#..............#",
    "#...#..............#",
    "#...#....####......#",
    "#...........#......#",
    "#......#....#......#",
    "#......#...........#",
    "#......####........#",
    "#..................#",
    "#..####............#",
    "#..............#...#",
    "#..............#...#",
    "#.................E#",
    "####################"
]


def create_world():

    walls = []
    key_position = (18, 1)
    exit_position = (18, 13)

    for row_index, row in enumerate(MAP):

        for col_index, tile in enumerate(row):

            x = col_index * TILE_SIZE
            y = row_index * TILE_SIZE

            if tile == "#":
                walls.append(
                    pygame.Rect(
                        x, y,
                        TILE_SIZE,
                        TILE_SIZE
                    )
                )

    return walls, key_position, exit_position


def draw_world(screen, walls):

    # Пол
    screen.fill((30, 30, 35))

    # Стены
    for wall in walls:

        pygame.draw.rect(
            screen,
            (65, 65, 75),
            wall
        )

        pygame.draw.rect(
            screen,
            (35, 35, 45),
            wall,
            2
        )