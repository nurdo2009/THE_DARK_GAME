import pygame


class Player:

    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 26, 26)

        self.speed = 180
        self.color = (100, 220, 130)

    def move(self, keys, walls, dt):

        dx = 0
        dy = 0

        if keys[pygame.K_w] or keys[pygame.K_UP]:
            dy = -1

        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            dy = 1

        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            dx = -1

        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            dx = 1

        # Диагональное движение
        direction = pygame.Vector2(dx, dy)

        if direction.length() > 0:
            direction = direction.normalize()

        # Движение по горизонтали
        self.rect.x += round(direction.x * self.speed * dt)

        for wall in walls:
            if self.rect.colliderect(wall):
                if direction.x > 0:
                    self.rect.right = wall.left
                elif direction.x < 0:
                    self.rect.left = wall.right

        # Движение по вертикали
        self.rect.y += round(direction.y * self.speed * dt)

        for wall in walls:
            if self.rect.colliderect(wall):
                if direction.y > 0:
                    self.rect.bottom = wall.top
                elif direction.y < 0:
                    self.rect.top = wall.bottom

    def draw(self, screen):

        # Тело персонажа
        pygame.draw.rect(
            screen,
            self.color,
            self.rect
        )

        # Голова
        pygame.draw.rect(
            screen,
            (220, 190, 150),
            (self.rect.x + 6, self.rect.y - 7, 14, 9)
        )