import pygame
pygame.init()

Width, Height = 800,400
screen = pygame.display.set_mode((Width, Height))
pygame.display.set_caption("Level Up Game")
BLUE = (0,150,255)
RED = (255,0,0)
BLACK = (255,255,255)
Green  = (0,255,0)

class Players(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((50,100))
        self.image.fill(BLACK)
        self.rect = self.image.get_rect(center = (Width//2, Height//2))
        self.speed = 5
    def updating(self, keys, enemy_group):
        if keys[pygame.K_LEFT]:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT]:
            self.rect.x += self.speed
        if keys[pygame.K_UP]:
            self.rect.y -= self.speed
        if keys[pygame.K_DOWN]:
            self.rect.y += self.speed
        border_touch = (self.rect.right >= Width or self.rect.left <= 0 or self.rect.top <= 0 or self.rect.bottom >= Height)
        collision = pygame.sprite.spritecollide(self, enemy_group, False)

        if collision:
            self.image.fill(RED)
        elif border_touch:
            self.image.fill(BLUE)
        else:
            self.image.fill(BLACK)

class Enemies(pygame.sprite.Sprite):
    def __init__(self,x,y):
        super().__init__()
        self.image = pygame.Surface((170, 70))
        self.image.fill(Green)
        self.rect = self.image.get_rect(center = (x,y))
        self.speed = 3
    def updating(self):
        self.rect.x += self.speed
        if self.rect.left <= 0 or self.rect.right >= Width:
            self.speed *= -1
    
player = Players()
enemy = Enemies(150,150)
players_group = pygame.sprite.Group(player)
enemies_group = pygame.sprite.Group(enemy)
clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
    keys = pygame.key.get_pressed()
    player.updating(keys, enemies_group)
    enemies_group.update()
    screen.fill((0,0,0))
    players_group.draw(screen)
    enemies_group.draw(screen)
    pygame.display.flip()
    clock.tick(60)