import pygame.sprite

import assets
import configs
import layer

class Background(pygame.sprite.Sprite):

  def __init__(self,index, *groups):
    self._layer = layer.Layer.BACKGROUND
    self.image = assets.get_sprites("background")
    self.rect = self.image.get_rect(topleft=(configs.SCREEN_WIDTH * index, 0))
    super().__init__(*groups)
  def update(self):
    self.rect.x -= configs.SCROLL_SPEED
    if self.rect.right <=0:
      self.rect.x = configs.SCREEN_WIDTH
