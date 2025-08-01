import pygame
from cell import Cell
from sudoku_generator import generate_sudoku

class Board:
    def __init__(self, width, height, screen, difficulty):
        self.width = width
        self.height = height
        self.screen = screen
        self.difficulty = difficulty
        self.rows = 9
        self.cols = 9
        self.selected_cell = None

        # determines the # of cells to remove based on difficulty
        if difficulty == "easy":
            self.removed = 30
        elif difficulty == "medium":
            self.removed = 40
        else:  # hard
            self.removed = 50

        # generates the puzzle
        self.original_board = generate_sudoku(9, self.removed)
        self.board = [[self.original_board[r][c] for c in range(9)] for r in range(9)]
        self.cells = [[Cell(self.board[r][c], r, c, screen) for c in range(9)] for r in range(9)]

    def draw(self):
        # draws the grid lines
        gap = self.width // 9
        for i in range(self.rows + 1):
            if i % 3 == 0:
                thick = 4
            else:
                thick = 1
            pygame.draw.line(self.screen, (0, 0, 0), (0, i * gap), (self.width, i * gap), thick)
            pygame.draw.line(self.screen, (0, 0, 0), (i * gap, 0), (i * gap, self.height - 60), thick)

        # draws each cell
        for row in self.cells:
            for cell in row:
                cell.draw()

    def select(self, row, col):
        self.clear_selection()
        self.cells[row][col].selected = True
        self.selected_cell = (row, col)

    def clear_selection(self):
        for row in self.cells:
            for cell in row:
                cell.selected = False

    def click(self, x, y):
        gap = self.width // 9
        if x < self.width and y < self.height - 60:
            col = x // gap
            row = y // gap
            return (int(row), int(col))
        return None

    def sketch(self, value):
        if self.selected_cell:
            row, col = self.selected_cell
            self.cells[row][col].set_sketched_value(value)

    def place_number(self, value):
        if self.selected_cell:
            row, col = self.selected_cell
            if self.original_board[row][col] == 0:
                self.cells[row][col].set_cell_value(value)

    def reset_to_original(self):
        for r in range(9):
            for c in range(9):
                self.cells[r][c].set_cell_value(self.original_board[r][c])
                self.cells[r][c].set_sketched_value(0)

    def is_full(self):
        for row in self.cells:
            for cell in row:
                if cell.value == 0:
                    return False
        return True

    def update_board(self):
        self.board = [[self.cells[r][c].value for c in range(9)] for r in range(9)]

    def find_empty(self):
        for r in range(9):
            for c in range(9):
                if self.cells[r][c].value == 0:
                    return (r, c)
        return None

    def check_board(self):
        # this just checks rows, columns, and 3x3 boxes
        for r in range(9):
            if not self.is_unique([self.cells[r][c].value for c in range(9)]):
                return False
        for c in range(9):
            if not self.is_unique([self.cells[r][c].value for r in range(9)]):
                return False
        for i in range(0, 9, 3):
            for j in range(0, 9, 3):
                box = []
                for r in range(3):
                    for c in range(3):
                        box.append(self.cells[i+r][j+c].value)
                if not self.is_unique(box):
                    return False
        return True

    def is_unique(self, group):
        nums = [num for num in group if num != 0]
        return len(nums) == len(set(nums))
