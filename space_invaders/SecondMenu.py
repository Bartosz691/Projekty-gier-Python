import pygame

class SecondMenu:
    def __init__(self):
        self.font = pygame.font.Font('Jalembe.ttf', 80)
        self.title = self.font.render("This is Second!", True,
                                                    (255, 255, 255))

        self.title_position =  (10, 10)
        self.main_menu = None

    def update(self, events):
        return self

    def draw(self, screen):
        screen.blit(self.title, self.title_position)