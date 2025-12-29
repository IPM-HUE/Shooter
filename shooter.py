import pygame, random,sys,os

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path,relative_path)

# ===== Pygame initialization =====
pygame.init()
pygame.mixer.init()
pygame.font.init()

# ===== Data =====
screenWidth = 800
screenHeight = 700
screen = pygame.display.set_mode((screenWidth, screenHeight))
pygame.display.set_caption("Space Shooter")
logo = pygame.transform.scale(pygame.image.load(resource_path("logo.jpg")), (64, 64))
pygame.display.set_icon(logo)

back = pygame.transform.scale(pygame.image.load(resource_path("backg.png")), (screenWidth, screenHeight))
clock = pygame.time.Clock()
fps = 60

# Fonts
font_score = pygame.font.SysFont("Arial", 30, True)
font_end = pygame.font.SysFont("Arial", 50, True, True)

# Sounds
pygame.mixer.music.load(resource_path("back_music.mp3"))
pygame.mixer.music.set_volume(0.4)
laser_sound = pygame.mixer.Sound(resource_path("laser_shot.wav"))
laser_sound.set_volume(1)
lost_sound = pygame.mixer.Sound(resource_path("lost_sound.wav"))
lost_sound.set_volume(1)

# Player
char_img = pygame.transform.scale_by(pygame.image.load(resource_path("ship.png")), 0.1)
charX = screenWidth // 2 - char_img.get_width() // 2
charY = screenHeight - char_img.get_height() - 10
charVel = 5
char_rect = char_img.get_rect(topleft=(charX, charY))

# Bullets
bullets = []
ship_bullet_img = pygame.image.load(resource_path("laser_blue.png"))
bullet_vel = 5

# Enemies
enemy_img = pygame.transform.rotate(pygame.transform.scale_by(pygame.image.load(resource_path("enemy.png")), 0.1), 180)
enemy_vel = 2
enemies = []
for _ in range(4):
    x = random.randint(0, screenWidth - enemy_img.get_width())
    y = random.randint(-150, -enemy_img.get_height())
    enemies.append(enemy_img.get_rect(topleft=(x, y)))

# Score
score_val = 0

# ===== Functions =====
def draw():
    screen.blit(back, (0, 0))
    score_text = font_score.render(f"Score: {score_val}", True, (255, 255, 255))
    screen.blit(score_text, (10, 10))
    screen.blit(char_img, (charX, charY))
    for enemy in enemies:
        screen.blit(enemy_img, enemy)
    for bullet in bullets:
        screen.blit(ship_bullet_img, bullet)
    pygame.display.update()


def endgame():
    pygame.mixer.music.stop()
    screen.blit(font_end.render("GAME ENDED...", True, (255, 255, 255)),(screenWidth//2 - 150, screenHeight//2 - 25))
    pygame.display.update()
    pygame.time.delay(1500)
    pygame.quit()
    exit()


def gameover():
    pygame.mixer.music.stop()
    lost_sound.play()
    screen.blit(font_end.render("GAME OVER...", True, (255, 255, 255)),(screenWidth//2 - 150, screenHeight//2 - 25))
    pygame.display.update()
    pygame.time.delay(5000)
    pygame.quit()
    exit()


# ===== Main Loop =====
def mainloop():
    global charX, charY, bullets, score_val

    run = True
    while run:
        clock.tick(fps)
        char_rect.topleft = (charX, charY)

        # ----- Event Handling -----
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                endgame()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    laser_sound.play()
                    bullet_rect = ship_bullet_img.get_rect(midbottom=(charX + char_img.get_width() // 2, charY))
                    bullets.append(bullet_rect)

        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            charX -= charVel
        if keys[pygame.K_RIGHT]:
            charX += charVel
        if keys[pygame.K_q]:
            endgame()
        if charX > screenWidth:
            charX = -char_img.get_width()
        if charX < -char_img.get_width():
            charX = screenWidth

        # ----- Update Bullets -----
        for bullet in bullets[:]:
            bullet.y -= bullet_vel
            if bullet.bottom < 0:
                bullets.remove(bullet)

        # ----- Update Enemies -----
        for enemy in enemies:
            enemy.y += enemy_vel
            if enemy.top > screenHeight:
                # Respawn at top
                enemy.x = random.randint(0, screenWidth - enemy_img.get_width())
                enemy.y = random.randint(-150, -enemy_img.get_height())
            # Collision with player
            if enemy.colliderect(char_rect):
                gameover()

        # ----- Bullet-Enemy Collision -----
        for bullet in bullets[:]:
            for enemy in enemies[:]:
                if bullet.colliderect(enemy):
                    bullets.remove(bullet)
                    enemies.remove(enemy)
                    # Respawn enemy
                    x = random.randint(0, screenWidth - enemy_img.get_width())
                    y = random.randint(-150, -enemy_img.get_height())
                    enemies.append(enemy_img.get_rect(topleft=(x, y)))
                    score_val += 1

        # ----- Draw everything -----
        draw()


# ===== Run Game =====
print("Press Q to quit")
pygame.time.delay(1000)
if __name__ == "__main__":
    mainloop()



#===========IPM==========#