import sys
import pygame
from board import Board

#default constants
SCREEN_HEIGHT, SCREEN_WIDTH = 600, 540
BOARD_HEIGHT, BOARD_WIDTH = 540, 540
BUTTON_HEIGHT, BUTTON_WIDTH = 45, 140
TEXT_COLOR = (255, 255, 255)
BUTTON_COLOR = (91, 91, 91)
BUTTON_TEXT_COLOR = (255, 255, 255)


BACKGROUND_COLOR = (201, 193, 159) # #C9C19F tannish background

#welcome screen
def draw_welcome(screen):
    '''draws title and subtitles'''

    text_render("Welcome to Sudoku", TEXT_COLOR, 60, (SCREEN_WIDTH // 2, 180), screen)
    text_render("Select Game Mode", TEXT_COLOR, 40, (SCREEN_WIDTH // 2, 300), screen)

def text_render(text, color, size, pos, screen):
    '''puts text centered at pos'''

    font = pygame.font.Font(None, size)
    surf = font.render(str(text), True, color)
    screen.blit(surf, surf.get_rect(center=pos))

def move_selection(board, key):
    '''moves the selected cell with the arrow keys, staying on the board'''
    if board.selected is None:
        board.select(0, 0)
        return
    row, col = board.selected.row, board.selected.col
    if key == pygame.K_UP and row > 0:
        row -= 1
    elif key == pygame.K_DOWN and row < 8:
        row += 1
    elif key == pygame.K_LEFT and col > 0:
        col -= 1
    elif key == pygame.K_RIGHT and col < 8:
        col += 1
    board.select(row, col)

#clickable buttons
class Button:
    '''creates buttons and positions'''
    def __init__(self, x, y, text, screen):
        self.rect = pygame.Rect(x, y, BUTTON_WIDTH, BUTTON_HEIGHT)
        self.text = text
        self.screen = screen

    def draw(self):
        pygame.draw.rect(self.screen, BUTTON_COLOR, self.rect, border_radius=8)
        text_render(self.text, BUTTON_TEXT_COLOR, 32, self.rect.center, self.screen)

    def clickable(self, pos):
        return self.rect.collidepoint(pos)

def main():
    '''sets up the game and allows to quit'''
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    pygame.display.set_caption("Sudoku")

    #start screen buttons
    easy_button = Button(30, 380, "EASY", screen)
    medium_button = Button(200, 380, "MEDIUM", screen)
    hard_button = Button(370, 380, "HARD", screen)
    difficulty_buttons = {"easy": easy_button, "medium": medium_button, "hard": hard_button}

    #game screen buttons (bottom strip under the board)
    reset_button = Button(30, 548, "RESET", screen)
    restart_button = Button(200, 548, "RESTART", screen)
    exit_button = Button(370, 548, "EXIT", screen)

    #end screen buttons (centered)
    end_exit_button = Button(200, 360, "EXIT", screen)
    end_restart_button = Button(200, 360, "RESTART", screen)

    #states
    game_menu = True
    game_running = False
    game_over = False
    won = False
    board = None

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            #start screen: pick a difficulty
            if game_menu and event.type == pygame.MOUSEBUTTONDOWN:
                for difficulty, button in difficulty_buttons.items():
                    if button.clickable(event.pos):
                        board = Board(BOARD_WIDTH, BOARD_HEIGHT, screen, difficulty)
                        game_menu = False
                        game_running = True
            
            elif game_running and event.type == pygame.MOUSEBUTTONDOWN:
                if exit_button.clickable(event.pos):
                    pygame.quit()
                    sys.exit()
                elif reset_button.clickable(event.pos):
                    board.reset_to_original()
                elif restart_button.clickable(event.pos):
                    board = None
                    game_running = False
                    game_menu = True
                else:
                    clicked = board.click(*event.pos)
                    if clicked is not None:
                        board.select(*clicked)

            if game_running and event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_UP, pygame.K_DOWN, pygame.K_LEFT, pygame.K_RIGHT):
                    move_selection(board, event.key)

                #only cells that started empty can be changed
                elif board.selected is not None and board.selected.editable:
                    #number keys 1-9 (top row or numpad) sketch a number
                    if pygame.K_1 <= event.key <= pygame.K_9:
                        board.sketch(event.key - pygame.K_0)
                    elif pygame.K_KP1 <= event.key <= pygame.K_KP9:
                        board.sketch(event.key - pygame.K_KP1 + 1)

                    #enter places the sketched number
                    elif event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                        sketched = board.selected.sketched_value  #check this name matches B's Cell
                        if sketched != 0:
                            board.place_number(sketched)
                            board.update_board()
                            #board is full, so check if it was solved right
                            if board.is_full():
                                won = board.check_board()
                                game_running = False
                                game_over = True

                    #backspace or delete clears the cell
                    elif event.key in (pygame.K_BACKSPACE, pygame.K_DELETE):
                        board.clear()

            #end screen: exit if won, restart if lost
            if game_over and event.type == pygame.MOUSEBUTTONDOWN:
                if won and end_exit_button.clickable(event.pos):
                    pygame.quit()
                    sys.exit()
                elif not won and end_restart_button.clickable(event.pos):
                    board = None
                    game_over = False
                    game_menu = True

        screen.fill(BACKGROUND_COLOR)
        if game_menu:
            draw_welcome(screen)
            for button in difficulty_buttons.values():
                button.draw()
        elif game_running:
            board.draw()
            exit_button.draw()
            restart_button.draw()
            reset_button.draw()
        elif game_over:
            if won:
                text_render("Game Won!", TEXT_COLOR, 70, (SCREEN_WIDTH // 2, 240), screen)
                end_exit_button.draw()
            else:
                text_render("Game Over :(", TEXT_COLOR, 70, (SCREEN_WIDTH // 2, 240), screen)
                end_restart_button.draw()

        pygame.display.update()
        clock.tick(60)

if __name__ == "__main__":
    main()