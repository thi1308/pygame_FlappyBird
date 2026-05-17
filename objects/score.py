import pygame

import assets
import configs
import layer


class Score(pygame.sprite.Sprite):
    def __init__(self, *groups):
        self._layer = layer.Layer.UI
        self.value = 0
        self.image = pygame.Surface((0, 0), pygame.SRCALPHA)
        self.rect = self.image.get_rect()
        super().__init__(*groups)
        self.set_value(0)

    def set_value(self, value):
        self.value = value
        digits = [assets.get_sprites(digit) for digit in str(value)]
        width = sum(digit.get_width() for digit in digits)
        height = max(digit.get_height() for digit in digits)

        self.image = pygame.Surface((width, height), pygame.SRCALPHA)
        x = 0
        for digit in digits:
            self.image.blit(digit, (x, 0))
            x += digit.get_width()

        self.rect = self.image.get_rect(midtop=(configs.SCREEN_WIDTH / 2, 30))
