import pygame
import assets
import configs
import objects.bird
import objects.background
import objects.floor
import objects.column
import objects.gamestart_message
import objects.gameover_message
import objects.score

pygame.init()

screen = pygame.display.set_mode(
    (configs.SCREEN_WIDTH, configs.SCREEN_HEIGHT)
)
pygame.display.set_caption("Flappy Bird")

clock = pygame.time.Clock()
column_create_event = pygame.USEREVENT
running = True
gameover = False
gamestarted = False
score = 0

assets.load_sprites()
assets.load_audios()
sprites = pygame.sprite.LayeredUpdates()
def create_sprites():
    sprites.empty()
    objects.background.Background(0, sprites)
    objects.background.Background(1, sprites)
    objects.floor.Floor(0, sprites)
    objects.floor.Floor(1, sprites)
    return (
        objects.bird.Bird(sprites),
        objects.gamestart_message.GameStartMessage(sprites),
        objects.score.Score(sprites),
    )

bird, gamestart_message, score_display = create_sprites()
gameover_message = objects.gameover_message.GameOverMessage()




pygame.time.set_timer(column_create_event, configs.COLUMN_INTERVAL)



while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == column_create_event and gamestarted and not gameover:
            objects.column.Column(sprites)
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not gamestarted and not gameover:
                gamestarted = True
                gamestart_message.kill()
                bird.handle_event(event)
            elif event.key == pygame.K_SPACE and gamestarted and not gameover:
                bird.handle_event(event)
            elif event.key in (pygame.K_SPACE, pygame.K_ESCAPE) and gameover:
                gameover = False
                gamestarted = False
                score = 0
                bird, gamestart_message, score_display = create_sprites()
                gameover_message = objects.gameover_message.GameOverMessage()

    if gamestarted and not gameover:
        sprites.update()

    if gamestarted and not gameover and bird.check_collision(sprites):
        gameover = True
        gamestarted = False
        assets.play_audio("hit")
        gameover_message.add(sprites)

    if gamestarted and not gameover:
        for sprite in sprites:
            if type(sprite) is objects.column.Column and sprite.is_passed():
                score += 1
                score_display.set_value(score)
                assets.play_audio("point")
    




    screen.fill(0)
    sprites.draw(screen)
    pygame.display.flip()
    clock.tick(configs.FPS)

pygame.quit()
