#!/usr/bin/python
# -*- coding: utf-8 -*-

import pygame
import sys
from pygame import Surface, Rect
from pygame.font import Font
from code.Const import C_YELLOW, WIN_WIDTH, WIN_HEIGHT, C_ORANGE, MENU_OPTION, C_WHITE, C_BLACK

class Menu:
    def __init__(self, window):
        self.window = window
        self.surf = pygame.image.load('./asset/orig.png').convert_alpha()
        self.rect = self.surf.get_rect(left=0, top=0)
        
        pygame.mixer.init()
        pygame.mixer_music.load('./asset/MenuJogo.wav')
        pygame.mixer_music.play(-1)
        
        self.menu_option = 0 

    def run(self, score_list): # <-- RECEBE A LISTA DE PONTUAÇÃO DO GAME
        while True:
            
            self.window.blit(source=self.surf, dest=self.rect)
            
            
            self.menu_text(50, "RUN", C_ORANGE, ((WIN_WIDTH / 2), 70))
            self.menu_text(50, "RABBIT", C_ORANGE, ((WIN_WIDTH / 2), 120))
            self.menu_text(14, "ENTER para selecionar", C_BLACK, (95, WIN_HEIGHT - 20))
            self.menu_text(14, "SPACEBAR para pular ", C_BLACK, (100, WIN_HEIGHT - 40))
            
            for i in range(len(MENU_OPTION)):
                if i == self.menu_option:
                    self.menu_text(20, MENU_OPTION[i], C_YELLOW, ((WIN_WIDTH / 2), 200 + 25 * i))
                else:
                    self.menu_text(20, MENU_OPTION[i], C_WHITE, ((WIN_WIDTH / 2), 200 + 25 * i))

            pygame.display.flip()

            # Captura de eventos dentro do loop do menu
            for event in pygame.event.get(): 
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                    
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_DOWN:
                        if self.menu_option < len(MENU_OPTION) - 1:
                            self.menu_option += 1
                        else:
                            self.menu_option = 0
                            
                    if event.key == pygame.K_UP:
                        if self.menu_option > 0:
                            self.menu_option -= 1
                        else:
                            self.menu_option = len(MENU_OPTION) - 1
                            
                    if event.key == pygame.K_RETURN:  # ENTER
                        # Se selecionou a opção de Score (Índice 1), abre o painel interno
                        if MENU_OPTION[self.menu_option] == MENU_OPTION[1]:
                            self.show_scoreboard(score_list)
                        else:
                            return MENU_OPTION[self.menu_option] 

    def show_scoreboard(self, score_list):
        """Sub-loop interno para renderizar o placar diretamente do Menu"""
        while True:
            self.window.blit(source=self.surf, dest=self.rect)
            
            self.menu_text(40, "MELHORES TEMPOS", C_ORANGE, (WIN_WIDTH / 2, 80))
            
            # Varre e desenha o ranking atualizado armazenado no Game
            y_offset = 160
            for i, item in enumerate(score_list):
                texto_linha = f"{i+1}. {item['name']} - {item['score']:.1f}s"
                self.menu_text(22, texto_linha, (0,0,0), (WIN_WIDTH / 2, y_offset + (i * 32)))
            
            self.menu_text(16, "Pressione ESC para voltar", C_YELLOW, (WIN_WIDTH / 2, WIN_HEIGHT - 25))
            pygame.display.flip()
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    # Teclas para sair do painel de recordes e voltar à seleção do menu
                    if event.key in [pygame.K_ESCAPE, pygame.K_BACKSPACE]:
                        return

    def menu_text(self, text_size: int, text: str, text_color: tuple, text_center_pos: tuple):
        text_font = pygame.font.SysFont(name="Lucida Sans Typewriter", size=text_size)
        text_surf = text_font.render(text, True, text_color).convert_alpha()
        text_rect = text_surf.get_rect(center=text_center_pos)
        self.window.blit(source=text_surf, dest=text_rect)