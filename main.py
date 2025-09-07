import pygame

pygame.init()

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Sprite Collision and Color Change")

WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)
YELLOW = (255, 255, 0)

class MySprite(pygame.sprite.Sprite):
    def __init__(self, color, x, y, size):
        super().__init__()
        self.original_color = color
        self.image = pygame.Surface([size, size])
        self.image.fill(self.original_color)
        self.rect = self.image.get_rect(topleft=(x, y))

    def change_color(self, new_color):
        self.image.fill(new_color)

sprite1 = MySprite(RED, 100, 250, 50)
sprite2 = MySprite(BLUE, 600, 250, 50)

all_sprites = pygame.sprite.Group()
all_sprites.add(sprite1, sprite2)

clock=pygame.time.Clock()
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        sprite1.rect.x -= 5
    if keys[pygame.K_RIGHT]:
        sprite1.rect.x += 5
    if keys[pygame.K_UP]:
        sprite1.rect.y -= 5
    if keys[pygame.K_DOWN]:
        sprite1.rect.y += 5

    if pygame.sprite.collide_rect(sprite1, sprite2):
        sprite1.change_color(YELLOW)
        sprite2.change_color(GREEN)
    else:
        sprite1.change_color(RED)
        sprite2.change_color(BLUE)

    screen.fill(WHITE)
    all_sprites.draw(screen)


    pygame.display.flip()
    clock.tick(90)

pygame.quit()