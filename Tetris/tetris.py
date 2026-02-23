import pygame
import random

pygame.font.init()
width, height = 300, 600
block_size = 30
cols, rows = width // block_size, height // block_size
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Tetris")

colors = [
    (0, 0, 0),
    (255, 0, 0),
    (0, 255, 0),
    (0, 0, 255),
    (255, 255, 0),
    (255, 165, 0),
    (128, 0, 128),
    (0, 255, 255)
]

score = 0
font = pygame.font.SysFont('Arial', 25, True, False)
game_over_font = pygame.font.SysFont('Arial', 50, True, False)

shapes = [
    [[1, 1, 1, 1]],
    [[1, 1, 1], [0, 1, 0]],
    [[1, 1], [1, 1]],
    [[0, 1, 1], [1, 1, 0]],
    [[1, 1, 0], [0, 1, 1]],
    [[1, 1, 1], [1, 0, 0]],
    [[1, 1, 1], [0, 0, 1]]
]


class Piece:
    def __init__(self, shape):
        self.shape = shape
        self.color = random.randint(1, len(colors) - 1)
        self.rotation = 0
        self.x = cols // 2 - len(shape[0]) // 2
        self.y = 0

    def get_shape(self):
        return self.shape

    def rotate(self):
        self.shape = list(zip(*self.shape[::-1]))


class Tetris:
    def __init__(self):
        self.grid = [[0] * cols for _ in range(rows)]
        self.current_piece = self.new_piece()
        self.next_piece = self.new_piece()
        self.game_over = False

    def new_piece(self):

        piece = Piece(random.choice(shapes))
        if self.check_collision(piece):
            self.game_over = True
        return piece

    def draw_grid(self):

        for y in range(rows):
            for x in range(cols):
                pygame.draw.rect(screen, colors[self.grid[y][x]],
                                 (x * block_size, y * block_size, block_size, block_size), 0)
                pygame.draw.rect(screen, (200, 200, 200), (x * block_size, y * block_size, block_size, block_size), 1)

    def draw_piece(self, piece):

        shape = piece.get_shape()
        for y, row in enumerate(shape):
            for x, block in enumerate(row):
                if block:
                    pygame.draw.rect(screen, colors[piece.color],
                                     ((piece.x + x) * block_size, (piece.y + y) * block_size, block_size, block_size),
                                     0)

    def freeze_piece(self):

        shape = self.current_piece.get_shape()
        for y, row in enumerate(shape):
            for x, block in enumerate(row):
                if block:
                    self.grid[self.current_piece.y + y][self.current_piece.x + x] = self.current_piece.color
        self.current_piece = self.next_piece
        self.next_piece = self.new_piece()
        if self.check_collision(self.current_piece):
            self.game_over = True

    def check_collision(self, piece):

        shape = piece.get_shape()
        for y, row in enumerate(shape):
            for x, block in enumerate(row):
                if block:
                    if (piece.x + x < 0 or piece.x + x >= cols or
                            piece.y + y >= rows or self.grid[piece.y + y][piece.x + x]):
                        return True
        return False

    def clear_lines(self):

        global score
        lines_to_clear = [i for i, row in enumerate(self.grid) if all(row)]
        num_cleared = len(lines_to_clear)
        score += num_cleared * 100

        for i in lines_to_clear:
            del self.grid[i]
            self.grid.insert(0, [0] * cols)

    def move_piece(self, dx):

        self.current_piece.x += dx
        if self.check_collision(self.current_piece):
            self.current_piece.x -= dx

    def drop_piece(self):

        self.current_piece.y += 1
        if self.check_collision(self.current_piece):
            self.current_piece.y -= 1
            self.freeze_piece()
            self.clear_lines()


def main():
    clock = pygame.time.Clock()
    tetris = Tetris()
    drop_time = 500
    last_drop = pygame.time.get_ticks()

    while True:
        screen.fill(colors[0])
        tetris.draw_grid()

        if tetris.game_over:

            game_over_text = game_over_font.render("Game Over", True, (255, 255, 255))
            screen.blit(game_over_text,
                        (width // 2 - game_over_text.get_width() // 2, height // 2 - game_over_text.get_height() // 2))
            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    return
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r:
                        main()
                    elif event.key == pygame.K_q:
                        pygame.quit()
                        return
        else:
            tetris.draw_piece(tetris.current_piece)

            text = font.render("Score: " + str(score), True, (255, 255, 255))
            screen.blit(text, (5, 5))

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    return
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_LEFT:
                        tetris.move_piece(-1)
                    if event.key == pygame.K_RIGHT:
                        tetris.move_piece(1)
                    if event.key == pygame.K_DOWN:
                        tetris.drop_piece()
                    if event.key == pygame.K_UP:
                        tetris.current_piece.rotate()
                        if tetris.check_collision(tetris.current_piece):
                            tetris.current_piece.rotate()

            current_time = pygame.time.get_ticks()
            if current_time - last_drop > drop_time:
                tetris.drop_piece()
                last_drop = current_time

            pygame.display.flip()
            clock.tick(60)


if __name__ == "__main__":
    main()

