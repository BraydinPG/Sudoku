class Cell:
    """A single cell in the Sudoku board."""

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
        """Set the cell's value."""
        self.value = value

    def set_sketched_value(self, value):
        """Set the cell's sketched value."""
        self.sketched_value = value
