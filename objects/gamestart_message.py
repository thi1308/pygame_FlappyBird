
from operator import index

import pygame

import assets
import configs
import layer
class GameStartMessage(pygame.sprite.Sprite):
    def __init__(self, *groups):
        self._layer = layer.Layer.UI
        self.image = assets.get_sprites("message")
        self.rect = self.image.get_rect(center=(configs.SCREEN_WIDTH / 2, configs.SCREEN_HEIGHT / 2))
        super().__init__(*groups)