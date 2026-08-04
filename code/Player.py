import pygame
from code.Entity import Entity

class Player(Entity):
    def __init__(self, name: str, position: tuple):
        super().__init__(name, position)
        self.novo_tamanho = (28, 28) 
        
        # 1. Carrega os 5 sprites da animação em uma lista
        sprites_originais = [
            pygame.image.load(f'./asset/coelho{i}.png').convert_alpha()
            for i in range(1, 6)
        ]
       
        self.sprites = []
        for sprite in sprites_originais:
            sprite_menor = pygame.transform.smoothscale(sprite, self.novo_tamanho)
            self.sprites.append(sprite_menor)
        
        self.current_frame = 0
        self.surf = self.sprites[self.current_frame]
        self.rect = self.surf.get_rect(topleft=position)
        
        # Controladores de tempo da animação
        self.animation_timer = 0
        self.frame_duration = 120 

        self.ground_y = position[1]      
        self.velocity_y = 0              
        self.gravity = 0.0025            
        self.jump_force = -0.75          
        self.is_jumping = False         
        

    def update(self, dt):
        # 1. Atualiza a animação 
        if not self.is_jumping:
            self.animation_timer += dt
            if self.animation_timer >= self.frame_duration:
                self.animation_timer = 0
                self.current_frame = (self.current_frame + 1) % len(self.sprites)
                self.surf = self.sprites[self.current_frame]
        else:
            self.current_frame = 2 
            self.surf = self.sprites[self.current_frame]

        # 2. Física do Pulo 
        if self.is_jumping:
            self.velocity_y += self.gravity * dt
  
            self.rect.y += self.velocity_y * dt
            
            # Checa se o player voltou ou passou do nível do chão
            if self.rect.y >= self.ground_y:
                self.rect.y = self.ground_y  
                self.velocity_y = 0          
                self.is_jumping = False     

    def move(self):
        """Monitora as teclas pressionadas a cada frame"""
        keys = pygame.key.get_pressed()
        
        # Se pressionar ESPAÇO e ele NÃO estiver pulando (estiver no chão)
        if keys[pygame.K_SPACE] and not self.is_jumping:
            self.velocity_y = self.jump_force 
            self.is_jumping = True            