class ThirdMenu:
    def __init__(self):
        self.font = pygame.font.Font('Jalembe.ttf', 80)
        self.title = self.font.render("This is Third!", True, (255, 255, 255))

        self.title_position = (10, 10)
        self.main_menu = None

    def update(selfself, events):
        for event in events: