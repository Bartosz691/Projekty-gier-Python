class MainMenu:
    def __init__(self):
        self.font = pygame.Font('fonts/Jalembe.ttf',80)
        self.title = self.font.render("Alien Invasion!", True, (255, 255, 255))

        self.title_position = (10, 10)
        self.second_menu = None
        self.third_menu = None

    def update(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    return self.second_menu
                if event.key == pygame.K_UP:


        return self

    def draw(self, screen):
        screen.blit(self.title, self.title_position)

class SecondMenu:

    def update(self, events):
            for event in events:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        return self.main_menu
                return self

    self.title_position = (10, 10)
        self.gameplay_scene = None

    def update(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    return self.gameplay_scene

  return self