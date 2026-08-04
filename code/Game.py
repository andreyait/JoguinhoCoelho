import pygame
import sys
from code.Level import Level
from code.Menu import Menu  
from code.Const import MENU_OPTION, WIN_HEIGHT, WIN_WIDTH

class Game:
    def __init__(self):
        pygame.init() 
        self.window = pygame.display.set_mode(size=(WIN_WIDTH, WIN_HEIGHT))
        pygame.display.set_caption("Jogo do Coelho")
        
        
        self.score_list = []

    def run(self):
        menu = Menu(self.window)
        
        while True:
            # Passamos a lista de scores atualizada para o menu poder exibir
            menu_return = menu.run(self.score_list) 

            if menu_return == MENU_OPTION[0]:
                level = Level(self.window, 'Level', self)
                level_return = level.run()
            elif menu_return == MENU_OPTION[2]:
                pygame.quit()
                sys.exit()