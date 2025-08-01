import pygame

class Cell:
    def __init__(self, value, row, col, screen):
        self.value = value          # finalized value
        self.sketched_value = 0     # temp value 
        self.row = row
        self.col = col
        self.screen = screen
        self.selected = False

        self.width = 540  # board width
        self.height = 540  # board height

    def set_cell_value(self, value):
        self.value = value

    def set_sketched_value(self, value):
        self.sketched_value = value

    def draw(self):
        gap = self.width // 9
        x = self.col * gap
        y = self.row * gap

        # draws the cells background
        if self.selected:
            pygame.draw.rect(self.screen, (255, 204, 204), (x, y, gap, gap))  

        # draws the final value
        if self.value != 0:
            font = pygame.font.SysFont("comicsans", 40)
            text = font.render(str(self.value), True, (0, 0, 0))
            self.screen.blit(text, (x + (gap // 2 - text.get_width() // 2),
                                    y + (gap // 2 - text.get_height() // 2)))
        # draws sketched value
        elif self.sketched_value != 0:
            font = pygame.font.SysFont("comicsans", 20)
            text = font.render(str(self.sketched_value), True, (128, 128, 128))
            self.screen.blit(text, (x + 5, y + 5))

        # draws the border
        pygame.draw.rect(self.screen, (0, 0, 0), (x, y, gap, gap), 1)
