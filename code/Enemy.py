import pygame
from code.Entity import Entity

class Enemy(Entity):
    def __init__(self, name: str, position: tuple):
        super().__init__(name, position)
        

        self.novo_tamanho = (30, 40) 
        self.surf = pygame.transform.smoothscale(self.surf, self.novo_tamanho)
        self.rect = self.surf.get_rect(topleft=position)
        self.speed_x = -0.2 

    def update(self, dt):
        self.rect.x += self.speed_x * dt

    def move(self):
        pass