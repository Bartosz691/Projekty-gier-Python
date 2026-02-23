import pygame
import random
from pygame.math import Vector2
from pygame.mixer import Sound

# Inicjalizacja Pygame
pygame.init()
screen = pygame.display.set_mode((800, 700))
pygame.display.set_caption("Roids")

# Ładowanie tła
background = pygame.image.load('space.jpeg')

# Funkcja do zawijania pozycji obiektu
def wrap_position(position, screen):
    x, y = position
    w, h = screen.get_size()
    return Vector2(x % w, y % h)

# Klasa statku
class Ship:
    def __init__(self, position):
        self.position = Vector2(position)
        self.image = pygame.image.load('spaceship.png')
        self.forward = Vector2(0, -1)
        self.angle = 0
        self.bullets = []
        self.can_shoot = 0  # Cooldown na strzelanie
        self.shoot_sound = Sound('shoot.mp3')

    def update(self):
        keys = pygame.key.get_pressed()

        # Sterowanie statkiem
        if keys[pygame.K_UP]:
            self.position += self.forward
        if keys[pygame.K_LEFT]:
            self.forward = self.forward.rotate(-3)  # Rotacja w lewo
        if keys[pygame.K_RIGHT]:
            self.forward = self.forward.rotate(3)  # Rotacja w prawo

        # Strzelanie
        if keys[pygame.K_SPACE] and self.can_shoot <= 0:
            bullet_velocity = self.forward * 5
            self.bullets.append(Bullet(self.position + self.forward * 20, bullet_velocity))
            self.can_shoot = 20  # Odstęp między strzałami
            self.shoot_sound.play()

        # Aktualizacja pocisków
        for bullet in self.bullets[:]:
            bullet.update()
            if bullet.is_out_of_bounds(screen.get_width(), screen.get_height()):
                self.bullets.remove(bullet)

        # Cooldown na strzelanie
        if self.can_shoot > 0:
            self.can_shoot -= 1

        # Zawijanie pozycji statku
        self.position = wrap_position(self.position, screen)

    def draw(self, screen):
        # Rotacja obrazu statku
        angle = self.forward.angle_to(Vector2(0, -1))
        rotated_image = pygame.transform.rotate(self.image, angle)
        rotated_rect = rotated_image.get_rect(center=self.position)
        screen.blit(rotated_image, rotated_rect.topleft)

        # Rysowanie pocisków
        for bullet in self.bullets:
            bullet.draw(screen)

# Klasa pocisku
class Bullet:
    def __init__(self, position, velocity):
        self.position = Vector2(position)
        self.velocity = velocity

    def update(self):
        self.position += self.velocity

    def draw(self, screen):
        pygame.draw.rect(screen, (255, 0, 0), [self.position.x, self.position.y, 5, 5])

    def is_out_of_bounds(self, width, height):
        return self.position.x < 0 or self.position.x > width or self.position.y < 0 or self.position.y > height

# Klasa asteroidy
class Asteroid:
    def __init__(self, position):
        self.position = Vector2(position)
        self.velocity = Vector2(random.uniform(-2, 2), random.uniform(-2, 2))
        self.image = pygame.image.load('asteroid1.png')
        self.radius = self.image.get_width() // 2
        self.explode = Sound('explode.mp3')

    def hit(self, position):
        if self.position.distance_to(position) <= self.radius:
            self.explode.play()
            return True
        return False

    def update(self):
        self.position += self.velocity
        self.position = wrap_position(self.position, screen)

    def draw(self, screen):
        blit_position = self.position - Vector2(self.image.get_width() // 2, self.image.get_height() // 2)
        screen.blit(self.image, blit_position)

# Inicjalizacja obiektów
ship = Ship((400, 350))
asteroids = [Asteroid((random.randint(0, screen.get_width()), random.randint(0, screen.get_height()))) for _ in range(10)]

# Czcionka do wyświetlania tekstu
font = pygame.font.Font('Jalembe.ttf', 80)
text_loser = font.render("You Lost!", True, (255, 255, 255))
text_loser_position = ((screen.get_width() - text_loser.get_width()) // 2, (screen.get_height() - text_loser.get_height()) // 2)

text_winner = font.render("You Win!", True, (255, 255, 255))
text_winner_position = ((screen.get_width() - text_winner.get_width()) // 2, (screen.get_height() - text_winner.get_height()) // 2)

# Zegar gry
clock = pygame.time.Clock()
game_over = False

# Główna pętla gry
while not game_over:
    clock.tick(60)  # Maksymalna liczba FPS

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_over = True

    # Rysowanie tła
    screen.blit(background, (0, 0))

    # Aktualizacja i rysowanie obiektów
    ship.update()
    ship.draw(screen)

    for asteroid in asteroids:
        asteroid.update()
        asteroid.draw(screen)

    # Kolizje między asteroidami a pociskami
    dead_bullets = []
    dead_asteroids = []

    for bullet in ship.bullets:
        for asteroid in asteroids:
            if asteroid.hit(bullet.position):
                dead_bullets.append(bullet)
                dead_asteroids.append(asteroid)

    # Usuwanie trafionych asteroid i pocisków
    for bullet in dead_bullets:
        if bullet in ship.bullets:
            ship.bullets.remove(bullet)

    for asteroid in dead_asteroids:
        if asteroid in asteroids:
            asteroids.remove(asteroid)

    # Sprawdzenie przegranej
    for asteroid in asteroids:
        if ship.position.distance_to(asteroid.position) <= asteroid.radius:
            screen.blit(text_loser, text_loser_position)
            pygame.display.update()
            pygame.time.wait(2000)
            game_over = True

    # Sprawdzenie wygranej
    if not asteroids:
        screen.blit(text_winner, text_winner_position)
        pygame.display.update()
        pygame.time.wait(2000)
        game_over = True

    pygame.display.update()

pygame.quit()
