

import pygame


WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)
LIGHT_RED = (255, 204, 204)
DARK_RED = (255, 0, 0)
GREEN = (0, 180, 0)

# font
def get_font(size, bold=False):
    return pygame.font.SysFont("comicsans", size, bold=bold)

# button
def draw_button(surface, rect, text, color=GRAY, text_color=BLACK, font_size=30):
    pygame.draw.rect(surface, color, rect)
    font = get_font(font_size)
    text_surf = font.render(text, True, text_color)
    text_rect = text_surf.get_rect(center=rect.center)
    surface.blit(text_surf, text_rect)
