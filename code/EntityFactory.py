import random

from code.Enemy import Enemy
from code.Player import Player
from code.Background import Background
from code.Const import WIN_HEIGHT, WIN_WIDTH

class EntityFactory:
    @staticmethod
    def get_entity(entity_name: str, position=(0,0)):
        match entity_name:
            case 'Lv':
                list_bg = []
                for i in range(4):
                    list_bg.append(Background(f'Lv{i}', (0 ,0)))
                    list_bg.append(Background(f'Lv{i}', (WIN_WIDTH ,0)))
                return list_bg
            case 'Player':
                return [Player('Player', (100, WIN_HEIGHT - 50))]
            
            case 'Enemy':
                # 1. Sorteia qual dos 3 obstáculos vai aparecer
                tipo_random = random.randint(1, 3)
                nome_imagem = f'obstaculo_{tipo_random}'
                
                posicao_chao = (WIN_WIDTH, WIN_HEIGHT - 65) 
                
                return [Enemy(nome_imagem, posicao_chao)]