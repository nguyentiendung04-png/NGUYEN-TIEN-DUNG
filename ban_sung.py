import pygame
import random
import sys

pygame.init()

# Setup Screen
WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Chinh Phuc Vu Tru - Game Ban Sung")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 30, 30)
GREEN = (30, 255, 30)
BLUE = (50, 150, 255)
YELLOW = (255, 255, 50)
ORANGE = (255, 150, 0)

clock = pygame.time.Clock()
FPS = 60

# Fonts
font = pygame.font.SysFont("Arial", 30, bold=True)
large_font = pygame.font.SysFont("Arial", 60, bold=True)

def draw_text(text, font, color, x, y):
    surface = font.render(text, True, color)
    rect = surface.get_rect()
    rect.midtop = (x, y)
    screen.blit(surface, rect)

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((50, 40), pygame.SRCALPHA)
        # Ve hinh phi thuyen
        pygame.draw.polygon(self.image, BLUE, [(25, 0), (0, 40), (50, 40)])
        pygame.draw.polygon(self.image, YELLOW, [(25, 10), (10, 35), (40, 35)])
        pygame.draw.polygon(self.image, ORANGE, [(20, 40), (30, 40), (25, 50)]) # Lua dong co
        
        self.rect = self.image.get_rect()
        self.rect.centerx = WIDTH // 2
        self.rect.bottom = HEIGHT - 20
        self.speedx = 0
        self.speedy = 0
        self.shoot_delay = 200 # Toc do ban (ms)
        self.last_shot = pygame.time.get_ticks()

    def update(self):
        self.speedx = 0
        self.speedy = 0
        keystate = pygame.key.get_pressed()
        if keystate[pygame.K_LEFT] or keystate[pygame.K_a]:
            self.speedx = -7
        if keystate[pygame.K_RIGHT] or keystate[pygame.K_d]:
            self.speedx = 7
        if keystate[pygame.K_UP] or keystate[pygame.K_w]:
            self.speedy = -7
        if keystate[pygame.K_DOWN] or keystate[pygame.K_s]:
            self.speedy = 7
        if keystate[pygame.K_SPACE]:
            self.shoot()
            
        self.rect.x += self.speedx
        self.rect.y += self.speedy
        
        # Gioi han khung hinh
        if self.rect.right > WIDTH:
            self.rect.right = WIDTH
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.bottom > HEIGHT:
            self.rect.bottom = HEIGHT
        if self.rect.top < 0:
            self.rect.top = 0

    def shoot(self):
        now = pygame.time.get_ticks()
        if now - self.last_shot > self.shoot_delay:
            self.last_shot = now
            bullet = Bullet(self.rect.centerx, self.rect.top)
            all_sprites.add(bullet)
            bullets.add(bullet)

class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        size = random.randint(25, 60)
        self.image = pygame.Surface((size, size), pygame.SRCALPHA)
        # Ve thien thach / Ke dich
        pygame.draw.circle(self.image, RED, (size//2, size//2), size//2)
        pygame.draw.circle(self.image, (150, 0, 0), (size//2, size//2), size//2 - 5)
        # Them chi tiet
        pygame.draw.circle(self.image, (100, 0, 0), (size//3, size//3), size//6)
        
        self.rect = self.image.get_rect()
        self.rect.x = random.randrange(0, WIDTH - self.rect.width)
        self.rect.y = random.randrange(-150, -50)
        self.speedy = random.randrange(2, 7)
        self.speedx = random.randrange(-2, 3)

    def update(self):
        self.rect.x += self.speedx
        self.rect.y += self.speedy
        if self.rect.top > HEIGHT + 10 or self.rect.left < -30 or self.rect.right > WIDTH + 30:
            self.rect.x = random.randrange(0, WIDTH - self.rect.width)
            self.rect.y = random.randrange(-150, -50)
            self.speedy = random.randrange(2, 7)

class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((6, 18), pygame.SRCALPHA)
        pygame.draw.rect(self.image, YELLOW, (0, 0, 6, 18), border_radius=3)
        self.rect = self.image.get_rect()
        self.rect.bottom = y
        self.rect.centerx = x
        self.speedy = -12

    def update(self):
        self.rect.y += self.speedy
        if self.rect.bottom < 0:
            self.kill()

class Explosion(pygame.sprite.Sprite):
    def __init__(self, center):
        super().__init__()
        self.image = pygame.Surface((40, 40), pygame.SRCALPHA)
        pygame.draw.circle(self.image, ORANGE, (20, 20), 20)
        pygame.draw.circle(self.image, YELLOW, (20, 20), 10)
        self.rect = self.image.get_rect()
        self.rect.center = center
        self.timer = pygame.time.get_ticks()
        
    def update(self):
        if pygame.time.get_ticks() - self.timer > 100:
            self.kill()

# Khoi tao nhom sprite
all_sprites = pygame.sprite.Group()
enemies = pygame.sprite.Group()
bullets = pygame.sprite.Group()

player = Player()
all_sprites.add(player)

for i in range(12): # So luong ke dich hien thi
    e = Enemy()
    all_sprites.add(e)
    enemies.add(e)

score = 0
lives = 3

# Hieu ung nen (Sao bay)
stars = []
for i in range(100):
    x = random.randrange(0, WIDTH)
    y = random.randrange(0, HEIGHT)
    speed = random.randrange(1, 5)
    stars.append([x, y, speed])

def show_game_over():
    screen.fill(BLACK)
    draw_text("GAME OVER", large_font, RED, WIDTH // 2, HEIGHT // 3)
    draw_text(f"Diem cua ban: {score}", font, WHITE, WIDTH // 2, HEIGHT // 2)
    draw_text("Nhan Phim Bat Ky De Choi Lai", font, GREEN, WIDTH // 2, HEIGHT * 2 // 3)
    pygame.display.flip()
    
    time.sleep(0.5)
    waiting = True
    while waiting:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYUP:
                waiting = False

def reset_game():
    global score, lives, all_sprites, enemies, bullets, player
    score = 0
    lives = 3
    all_sprites = pygame.sprite.Group()
    enemies = pygame.sprite.Group()
    bullets = pygame.sprite.Group()
    player = Player()
    all_sprites.add(player)
    for i in range(12):
        e = Enemy()
        all_sprites.add(e)
        enemies.add(e)

running = True
game_over = False

import time # Can thiet de dung game khi chet

while running:
    if game_over:
        show_game_over()
        reset_game()
        game_over = False
        
    clock.tick(FPS)
    
    # Kiem tra su kien
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Cap nhat logic chung
    all_sprites.update()
    
    # Xu ly va cham: Dan trung Dich
    hits = pygame.sprite.groupcollide(enemies, bullets, True, True)
    for hit in hits:
        score += 10
        expl = Explosion(hit.rect.center)
        all_sprites.add(expl)
        e = Enemy()
        all_sprites.add(e)
        enemies.add(e)
        
    # Xu ly va cham: Dich trung Nguoi choi
    hits = pygame.sprite.spritecollide(player, enemies, True)
    for hit in hits:
        lives -= 1
        expl = Explosion(hit.rect.center)
        all_sprites.add(expl)
        e = Enemy()
        all_sprites.add(e)
        enemies.add(e)
        if lives <= 0:
            game_over = True
            
    # Ve Frame moi
    screen.fill(BLACK)
    
    # Ve bau troi day sao
    for star in stars:
        star[1] += star[2]
        if star[1] > HEIGHT:
            star[1] = 0
            star[0] = random.randrange(0, WIDTH)
        pygame.draw.circle(screen, WHITE, (star[0], star[1]), 1)
        
    all_sprites.draw(screen)
    draw_text(f"Diem: {score}", font, WHITE, 80, 20)
    draw_text(f"Mang: {lives}", font, RED, WIDTH - 80, 20)
    
    pygame.display.flip()

pygame.quit()
