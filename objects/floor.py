
import pygame.sprite
import assets
import configs
import layer


class Floor(pygame.sprite.Sprite):
    def __init__(self,index, *groups):
        self._layer = layer.Layer.FLOOR
        self.image = assets.get_sprites("floor")
        self.rect = self.image.get_rect(bottomleft=(configs.SCREEN_WIDTH * index, configs.SCREEN_HEIGHT))
        self.mask = pygame.mask.from_surface(self.image)
        super().__init__(*groups)
    def update(self):
        self.rect.x -= configs.SCROLL_SPEED
        if self.rect.right <=0:
            self.rect.x = configs.SCREEN_WIDTH
