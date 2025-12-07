from pygame import *
from random import randint
import pygame

font.init()
font1 = font.Font(None, 80)
win_msg = font1.render('YOU WIN!', True, (255, 255, 255))
lose_msg = font1.render('YOU LOSE!', True, (180, 0, 0))

font2 = font.Font(None, 36)

mixer.init()
mixer.music.load('galaxy2.mp3')
mixer.music.play()
fire_sound = mixer.Sound('laser.mp3')

img_back = 'galaxy1.jpg'
img_bullet = 'bullet1.png'
img_hero = 'rocket1.webp'
img_enemy = 'ufo1.webp'
img_enemy2 = 'ufo2.png'
img_enemy3 = 'asteroid1.png'
img_enemy4 = 'ufo3.webp'
img_boss = 'ufoboss.webp'

score = 0
goal = 30
lost = 0
max_lost = 3

class GameSprite(sprite.Sprite):
    def __init__(self, img, x, y, sx, sy, speed):
        super().__init__()
        self.image = transform.scale(image.load(img), (sx, sy))
        self.speed = speed
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))


class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < win_width - 80:
            self.rect.x += self.speed
        if keys[K_UP] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.y < win_height - 100:
            self.rect.y += self.speed
        if keys[K_SPACE]:
            ship.fire()

    def fire(self):
        bullet = Bullet(img_bullet, self.rect.centerx, self.rect.top, 15, 20, -10)
        bullets.add(bullet)


class Enemy(GameSprite):
    def update(self):
        global lost
        self.rect.y += self.speed
        if self.rect.y > win_height:
            self.rect.x = randint(80, win_width - 80)
            self.rect.y = 0
            lost += 1


class Boss(GameSprite):
    def __init__(self, img, x, y, sx, sy, speed, hp):
        super().__init__(img, x, y, sx, sy, speed)
        self.hp = hp
        self.side = "left"

    def update(self):
        # boss bergerak kiri-kanan
        if self.rect.x <= 30:
            self.side = "right"
        if self.rect.x >= win_width - 200:
            self.side = "left"

        if self.side == "left":
            self.rect.x -= self.speed
        else:
            self.rect.x += self.speed


class Bullet(GameSprite):
    def update(self):
        self.rect.y += self.speed
        if self.rect.y < 0:
            self.kill()


win_width = 700
win_height = 500
display.set_caption('Shooter')
window = display.set_mode((win_width, win_height))

background = transform.scale(image.load(img_back), (win_width, win_height))

ship = Player(img_hero, 5, win_height - 100, 80, 100, 10)

monsters = sprite.Group()
for i in range(6):
    monsters.add(Enemy(img_enemy, randint(80, win_width - 80), -40, 80, 50, randint(1, 5)))
    monsters.add(Enemy(img_enemy2, randint(80, win_width - 80), -40, 80, 50, randint(1, 5)))
    monsters.add(Enemy(img_enemy3, randint(80, win_width - 80), -40, 80, 50, randint(1, 5)))
    monsters.add(Enemy(img_enemy4, randint(80, win_width - 80), -40, 80, 50, randint(1, 5)))

bullets = sprite.Group()

# boss muncul nanti
boss_spawned = False
boss = None

finish = False
run = True

while run:
    for e in event.get():
        if e.type == QUIT:
            run = False
        elif e.type == KEYDOWN:
            if e.key == K_SPACE:
                fire_sound.play()
                ship.fire()

    if not finish:
        window.blit(background, (0, 0))

        # tampilkan score & missed
        window.blit(font2.render("Score: " + str(score), True, (255, 255, 255)), (10, 20))
        window.blit(font2.render("Missed: " + str(lost), True, (255, 255, 255)), (10, 50))

        ship.update()
        bullets.update()

        # sebelum boss muncul, update enemy biasa
        if not boss_spawned:
            monsters.update()

        ship.reset()
        monsters.draw(window)
        bullets.draw(window)

        # =======================
        # COLLISION DENGAN ENEMY
        # =======================
        if not boss_spawned:
            hits = sprite.groupcollide(monsters, bullets, True, True)
            for _ in hits:
                score += 1
                monsters.add(Enemy(img_enemy, randint(80, win_width - 80), -40, 80, 50, randint(1, 5)))

        # =======================
        # SPAWN BOSS
        # =======================
        if score >= goal and not boss_spawned:
            boss = Boss(img_boss, 200, 50, 200, 150, 5, 100)  # HP = 100
            boss_spawned = True
            monsters.empty()  # hapus musuh biasa

        # =======================
        # BOSS FIGHT
        # =======================
        if boss_spawned:
            boss.update()
            boss.reset()

            # bullet kena boss → boss hp -=5
            boss_hits = sprite.spritecollide(boss, bullets, True)
            for b in boss_hits:
                boss.hp -= 5

            # tampilkan HP boss
            window.blit(font2.render(f"Boss HP: {boss.hp}", True, (255, 50, 50)), (500, 20))

            # menang
            if boss.hp <= 0:
                finish = True
                window.blit(win_msg, (200, 200))

        # kalah
        if (sprite.spritecollide(ship, monsters, False) or lost >= max_lost) and not boss_spawned:
            finish = True
            window.blit(lose_msg, (200, 200))

        display.update()

    time.delay(50)
