import pygame
from pygame.locals import *

pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Breaking Bricks 2")
clock = pygame.time.Clock()

# Ładowanie zasobów
bat = pygame.image.load('paddle.png').convert_alpha()
bat_rect = bat.get_rect()
bat_rect[1] = screen.get_height() - 100

ball = pygame.image.load('football.png').convert_alpha()
ball_rect = ball.get_rect()
ball_start = (200, 200)
ball_speed = [3.0, 3.0]
ball_served = False
sx, sy = ball_speed
ball_rect.topleft = ball_start

brick = pygame.image.load('wall.png').convert_alpha()
brick_rect = brick.get_rect()
bricks = []
brick_rows = 5
brick_gap = 10
brick_cols = screen.get_width() // (brick_rect.width + brick_gap)
side_gap = (screen.get_width() - (brick_rect.width + brick_gap) * brick_cols + brick_gap) // 2

# Tworzenie cegieł
for y in range(brick_rows):
    brickY = y * (brick_rect.height + brick_gap)
    for x in range(brick_cols):
        brickX = x * (brick_rect.width + brick_gap) + side_gap
        bricks.append((brickX, brickY))

game_over = False
bat_speed = 0.5
while not game_over:
    dt = clock.tick(50) / 1000.0  # Użycie czasu w sekundach dla dokładności
    screen.fill((0, 0, 0))

    # Rysowanie cegieł
    for b in bricks:
        screen.blit(brick, b)

    # Rysowanie paletki i piłki
    screen.blit(bat, bat_rect)
    screen.blit(ball, ball_rect)

    # Obsługa zdarzeń
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_over = True

    # Ruch paletki
    pressed = pygame.key.get_pressed()
    if pressed[K_LEFT] and bat_rect.left > 0:
        bat_rect.x -= bat_speed * dt * 1000
    if pressed[K_RIGHT] and bat_rect.right < screen.get_width():
        bat_rect.x += bat_speed * dt * 1000

    # Start piłki
    if pressed[K_SPACE] and not ball_served:
        ball_served = True
        ball_speed = [3.0, -3.0]  # Piłka startuje do góry

    # Ruch piłki
    if ball_served:
        ball_rect.x += ball_speed[0]
        ball_rect.y += ball_speed[1]

    # Odbicia piłki od paletki
    if bat_rect.colliderect(ball_rect) and ball_speed[1] > 0:
        ball_speed[1] *= -1

    # Odbicia piłki od ścian
    if ball_rect.left <= 0 or ball_rect.right >= screen.get_width():
        ball_speed[0] *= -1
    if ball_rect.top <= 0:
        ball_speed[1] *= -1

    # Sprawdzenie, czy piłka spadła
    if ball_rect.bottom >= screen.get_height():
        ball_served = False
        ball_rect.topleft = ball_start

    # Kolizje z cegłami
    hit_brick = None
    for brick_pos in bricks:
        brick_rect.topleft = brick_pos
        if brick_rect.colliderect(ball_rect):
            hit_brick = brick_pos
            ball_speed[1] *= -1  # Zmiana kierunku piłki
            break

    if hit_brick:
        bricks.remove(hit_brick)

    # Aktualizacja ekranu
    pygame.display.update()

pygame.quit()
