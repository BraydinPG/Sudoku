import pygame 
"""Python library that handles opening window, drawing shapes and text"""

"""Assigning names for colors"""
CELL_SIZE = 60
BLACK = (0,0,0)
WHITE = (255,255,255)
GRAY = (128,128,128)
LIGHT_GRAY = (200,200,200)
RED = (255,0,0)

class Cell: 
    """A single cell in the Sudoku board"""
    def __init__(self, value, row, col, screen):
        """Create a cell with a value, a board position, and a screen."""
        self.value = value
        self.row = row
        self.col = col
        self.screen = screen
        self.sketched_value = 0
        self.selected = False
        self.editable = value == 0

    def set_cell_value(self, value): 
        """Set the cell's value"""
        self.value = value

    def set_sketched_value(self, value): 
        """Set the cell's sketched value."""
        self.sketched_value = value

    def draw(self): 
        """Draw the cell and its value."""
        x = self.col * CELL_SIZE
        y = self.row * CELL_SIZE
        rect = pygame.Rect(x, y, CELL_SIZE,CELL_SIZE) 
        #Creates rectangle with specified dimensions x,y with height and width cell size

        #Draw background screen and outlindes
        pygame.draw.rect(self.screen, WHITE, rect)
        pygame.draw.rect(self.screen,LIGHT_GRAY,rect, 1)

        
        #Sketched number shows until value is entered in cell
        if self.value != 0: #Creating text image from fonts, centering to middle of the cell
            font = pygame.font.Font(None,40)
            text = font.render(str(self.value), True, BLACK)
            self.screen.blit(text,text.get_rect(center=rect.center))
        elif self.sketched_value != 0: #Creates smaller number guessing players type before Enter
            font = pygame.font.Font(None, 28)
            text = font.render(str(self.sketched_value), True, GRAY)
            self.screen.blit(text, (x + 5, y + 5))

        if self.selected:#outlined selected cell in red
            pygame.draw.rect(self.screen,RED, rect, 3)