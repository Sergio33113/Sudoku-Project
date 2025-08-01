import pygame
import sys
from board import Board


pygame.init()

# window setup
WIDTH, HEIGHT = 540, 600
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Sudoku")


WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)
RED = (255, 0, 0)


def draw_buttons():
    font = pygame.font.SysFont("comicsans", 30)

    reset_button = pygame.Rect(20, 550, 100, 40)
    restart_button = pygame.Rect(220, 550, 100, 40)
    exit_button = pygame.Rect(420, 550, 100, 40)

    pygame.draw.rect(WIN, GRAY, reset_button)
    pygame.draw.rect(WIN, GRAY, restart_button)
    pygame.draw.rect(WIN, GRAY, exit_button)

    WIN.blit(font.render("Reset", True, BLACK), (reset_button.x + 15, reset_button.y + 5))
    WIN.blit(font.render("Restart", True, BLACK), (restart_button.x + 5, restart_button.y + 5))
    WIN.blit(font.render("Exit", True, BLACK), (exit_button.x + 20, exit_button.y + 5))

    return reset_button, restart_button, exit_button


def draw_start_menu():
    WIN.fill(WHITE)
    font = pygame.font.SysFont("comicsans", 40)
    title = font.render("Select Difficulty", True, BLACK)
    WIN.blit(title, (WIDTH // 2 - title.get_width() // 2, 100))

    easy = pygame.Rect(WIDTH // 2 - 75, 180, 150, 50)
    medium = pygame.Rect(WIDTH // 2 - 75, 260, 150, 50)
    hard = pygame.Rect(WIDTH // 2 - 75, 340, 150, 50)

    pygame.draw.rect(WIN, GRAY, easy)
    pygame.draw.rect(WIN, GRAY, medium)
    pygame.draw.rect(WIN, GRAY, hard)

    WIN.blit(font.render("Easy", True, BLACK), (easy.x + 25, easy.y + 5))
    WIN.blit(font.render("Medium", True, BLACK), (medium.x + 10, medium.y + 5))
    WIN.blit(font.render("Hard", True, BLACK), (hard.x + 25, hard.y + 5))

    pygame.display.update()
    return easy, medium, hard


def draw_end_screen(message):
    WIN.fill(WHITE)
    font = pygame.font.SysFont("comicsans", 50)
    text = font.render(message, True, (0, 150, 0) if message == "You Win!" else (200, 0, 0))
    WIN.blit(text, (WIDTH // 2 - text.get_width() // 2, 200))

    font_small = pygame.font.SysFont("comicsans", 30)
    restart_button = pygame.Rect(WIDTH // 2 - 75, 300, 150, 50)
    pygame.draw.rect(WIN, GRAY, restart_button)
    WIN.blit(font_small.render("Restart", True, BLACK), (restart_button.x + 20, restart_button.y + 10))

    pygame.display.update()
    return restart_button


def main():
    running = True
    board = None
    game_state = "start"
    selected_difficulty = None

    while running:
        if game_state == "start":
            easy, medium, hard = draw_start_menu()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    x, y = pygame.mouse.get_pos()
                    if easy.collidepoint(x, y):
                        selected_difficulty = "easy"
                        board = Board(540, 600, WIN, selected_difficulty)
                        game_state = "play"
                    elif medium.collidepoint(x, y):
                        selected_difficulty = "medium"
                        board = Board(540, 600, WIN, selected_difficulty)
                        game_state = "play"
                    elif hard.collidepoint(x, y):
                        selected_difficulty = "hard"
                        board = Board(540, 600, WIN, selected_difficulty)
                        game_state = "play"

        elif game_state == "play":
            WIN.fill(WHITE)
            board.draw()
            reset_button, restart_button, exit_button = draw_buttons()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.MOUSEBUTTONDOWN:
                    x, y = pygame.mouse.get_pos()
                    if y < 540:
                        clicked = board.click(x, y)
                        if clicked:
                            row, col = clicked
                            board.select(row, col)
                    elif reset_button.collidepoint(x, y):
                        board.reset_to_original()
                    elif restart_button.collidepoint(x, y):
                        game_state = "start"
                    elif exit_button.collidepoint(x, y):
                        pygame.quit()
                        sys.exit()

                if event.type == pygame.KEYDOWN:
                    if event.key in [pygame.K_1, pygame.K_KP1]:
                        board.sketch(1)
                    elif event.key in [pygame.K_2, pygame.K_KP2]:
                        board.sketch(2)
                    elif event.key in [pygame.K_3, pygame.K_KP3]:
                        board.sketch(3)
                    elif event.key in [pygame.K_4, pygame.K_KP4]:
                        board.sketch(4)
                    elif event.key in [pygame.K_5, pygame.K_KP5]:
                        board.sketch(5)
                    elif event.key in [pygame.K_6, pygame.K_KP6]:
                        board.sketch(6)
                    elif event.key in [pygame.K_7, pygame.K_KP7]:
                        board.sketch(7)
                    elif event.key in [pygame.K_8, pygame.K_KP8]:
                        board.sketch(8)
                    elif event.key in [pygame.K_9, pygame.K_KP9]:
                        board.sketch(9)
                    elif event.key == pygame.K_RETURN:
                        row, col = board.selected_cell
                        cell = board.cells[row][col]
                        if cell.sketched_value != 0:
                            board.place_number(cell.sketched_value)
                            board.update_board()
                            if board.is_full():
                                if board.check_board():
                                    game_state = "win"
                                else:
                                    game_state = "lose"
            pygame.display.update()

        elif game_state in ("win", "lose"):
            restart_button = draw_end_screen("You Win!" if game_state == "win" else "Game Over")
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    x, y = pygame.mouse.get_pos()
                    if restart_button.collidepoint(x, y):
                        game_state = "start"

if __name__ == "__main__":
    main()
