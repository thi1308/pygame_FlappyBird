import pygame
import assets
import configs
from objects import bird
import objects.background
import objects.floor
import objects.column

pygame.init()

screen = pygame.display.set_mode(
    (configs.SCREEN_WIDTH, configs.SCREEN_HEIGHT)
)

clock = pygame.time.Clock()
column_create_event = pygame.USEREVENT
running = True

assets.load_sprites()
sprites = pygame.sprite.LayeredUpdates()

objects.background.Background(0, sprites)
objects.background.Background(1, sprites)
objects.floor.Floor(0, sprites)
objects.floor.Floor(1, sprites)
bird = objects.bird.Bird(sprites)

pygame.time.set_timer(column_create_event, 1500)



while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == column_create_event:
            objects.column.Column(sprites)

    screen.fill("pink")
    sprites.draw(screen)
    sprites.update()





    sprites.draw(screen)
    pygame.display.flip()
    clock.tick(configs.FPS)

pygame.quit()