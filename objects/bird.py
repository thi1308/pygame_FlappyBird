
from operator import index

import pygame

import assets
import configs
import layer      
class Bird(pygame.sprite.Sprite):
 def __init__(self, *groups):
        self._layer = layer.Layer.PLAYER
        self.images = [
            assets.get_sprites("redbird-upflap"),
            assets.get_sprites("redbird-midflap"),
            assets.get_sprites("redbird-downflap")
        ]
        self.image = self.images[0]
        self.rect = self.image.get_rect(topleft = (0,0))
        super().__init__(*groups)
 def update(self):
     self.images.insert(0, self.images.pop())
     self.image = self.images[0]
     
