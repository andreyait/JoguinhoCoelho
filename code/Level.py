import sys
import random
import pygame
from code.Entity import Entity
from code.Const import C_WHITE, C_BLACK, WIN_HEIGHT, WIN_WIDTH
from code.EntityFactory import EntityFactory

class Level:
    def __init__(self, window, name, game):
        self.window = window
        self.name = name
        self.game = game 
        self.entity_list: list[Entity] = []
        
        # Variáveis para controle de tempo e spawn
        self.play_time = 0
        self.spawn_timer = 0
        self.min_spawn_time = 1300  
        self.max_spawn_time = 2800  
        self.next_spawn_cooldown = random.randint(self.min_spawn_time, self.max_spawn_time)
        
        # Variáveis de Máquina de Estados do Game Over
        self.game_over = False
        self.final_time = 0.0       
        self.player_name = ""       
        self.screen_state = "GAME_OVER"  

    def reset_game(self):
        """Limpa o cenário e reseta as variáveis toda vez que a fase inicia"""
        self.entity_list.clear()
        self.play_time = 0
        self.spawn_timer = 0
        self.game_over = False
        self.player_name = ""
        self.final_time = 0.0
        self.screen_state = "GAME_OVER"
        
        self.entity_list.extend(EntityFactory.get_entity('Lv'))
        self.player_list = EntityFactory.get_entity('Player')
        self.player = self.player_list[0]
        self.entity_list.extend(self.player_list)
        self.next_spawn_cooldown = random.randint(self.min_spawn_time, self.max_spawn_time)

    def run(self):
        self.reset_game()
        pygame.mixer_music.load('./asset/MenuJogo.wav')
        pygame.mixer_music.play(-1)
        clock = pygame.time.Clock()
        
        while True:
            dt = clock.tick(60)
            
            if not self.game_over:
                self.play_time += dt
                
                # --- SISTEMA DE SPAWN INFINITO ---
                self.spawn_timer += dt
                if self.spawn_timer >= self.next_spawn_cooldown:
                    self.spawn_timer = 0
                    self.next_spawn_cooldown = random.randint(self.min_spawn_time, self.max_spawn_time)
                    self.entity_list.extend(EntityFactory.get_entity('Enemy'))

                for ent in self.entity_list:
                    self.window.blit(source=ent.surf, dest=ent.rect)
                    ent.move()
                    ent.update(dt) 
                
                # --- LIMPEZA DE MEMÓRIA (Garbage Collection) ---
                for ent in self.entity_list[:]:  
                    if 'obstaculo' in ent.name and ent.rect.right < 0:
                        self.entity_list.remove(ent)

                # --- VERIFICAÇÃO DE COLISÃO ---
                for ent in self.entity_list:
                    if 'obstaculo' in ent.name and self.player.rect.colliderect(ent.rect):
                        self.game_over = True
                        self.final_time = self.play_time / 1000
                        pygame.mixer_music.stop()
                        
            # === SE FOR GAME OVER ===
            else:
                for ent in self.entity_list:
                    self.window.blit(source=ent.surf, dest=ent.rect)

                if self.screen_state == "GAME_OVER":
                    self.level_text(32, 'GAME OVER', (255, 0, 0), (WIN_WIDTH // 2, WIN_HEIGHT // 2 - 60))

                    nome_exibido = self.player_name + "_" * (3 - len(self.player_name))
                    nome_formatado = " ".join(nome_exibido) 

                    self.level_text(24, 'INSIRA SUAS INICIAIS (3 LETRAS):', (255, 0, 255), (WIN_WIDTH // 2, WIN_HEIGHT // 2 + 10))
                    self.level_text(28, nome_formatado, C_WHITE, (WIN_WIDTH // 2, WIN_HEIGHT // 2 + 50))
                    
                    if len(self.player_name) == 3:
                        self.level_text(20, 'Pressione ENTER para confirmar', C_BLACK, (WIN_WIDTH // 2, WIN_HEIGHT // 2 + 95))
                
                elif self.screen_state == "NEW_RECORD":
                    self.level_text(32, 'RECORDE SALVO!', (0, 255, 255), (WIN_WIDTH // 2, WIN_HEIGHT // 2 - 30))
                    self.level_text(20, f'Iniciais {self.player_name} salvas com sucesso!', (0, 0, 0), (WIN_WIDTH // 2, WIN_HEIGHT // 2 + 20))
                    self.level_text(18, 'Pressione ESPAÇO para voltar ao Menu', C_WHITE, (WIN_WIDTH // 2, WIN_HEIGHT // 2 + 70))
                                
            # --- MONITOR DE EVENTOS DE TECLADO ---
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                    
                if event.type == pygame.KEYDOWN and self.game_over:
                    if self.screen_state == "GAME_OVER":
                        if event.key == pygame.K_BACKSPACE:
                            self.player_name = self.player_name[:-1]
                        
                        elif event.key == pygame.K_RETURN and len(self.player_name) == 3:
                            novo_score = {"name": self.player_name, "score": self.final_time}
                            self.game.score_list.append(novo_score)
                            self.game.score_list = sorted(self.game.score_list, key=lambda x: x["score"], reverse=True)[:5]
                            self.screen_state = "NEW_RECORD"
                        
                        elif len(self.player_name) < 3 and event.unicode.isalpha():
                            self.player_name += event.unicode.upper()
                    
                    elif self.screen_state == "NEW_RECORD":
                        if event.key == pygame.K_SPACE:
                            pygame.mixer_music.stop() 
                            return 

            # HUD superior fixa do nível 
            if not self.game_over:
                self.level_text(14, f'{self.name} - Tempo: {self.play_time / 1000 :.1f}s', C_WHITE, (60, 20))
                self.level_text(14, f'{self.name} - FPS: {clock.get_fps() :.0f}', C_WHITE, (WIN_WIDTH - 60 ,10))
            
            pygame.display.flip()

    def level_text(self, text_size: int, text: str, text_color: tuple, text_center_pos: tuple):
        text_font = pygame.font.SysFont(name="Lucida Sans Typewriter", size=text_size)
        text_surf = text_font.render(text, True, text_color).convert_alpha()
        text_rect = text_surf.get_rect(center=text_center_pos)
        self.window.blit(source=text_surf, dest=text_rect)