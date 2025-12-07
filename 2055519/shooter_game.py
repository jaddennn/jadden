from pygame import *
from random import randint
import pygame

font.init()
font1 = font.Font(None, 80)
win = font1.render('YOU WIN!',True, (255, 255, 255))
lose = font1.render('YOU LOSE!',True, (180, 0, 0))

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

score = 0
goal = 30
lost = 0
max_lost = 3 

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        sprite.Sprite.__init__(self)

        self.image = transform.scale(image.load(player_image), (size_x, size_y))
        self.speed = player_speed

        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < win_width - 80:
            self.rect.x += self.speed
        if keys[K_UP] and self.rect.y < win_width - 80:
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.y < win_width - 80:
            self.rect.y += self.speed
        if keys[K_SPACE]:
            ship.fire()


    def fire(self):
        bullet = Bullet(img_bullet, self.rect.centerx, self.rect.top, 15, 20, -15)
        bullets.add(bullet)

class Enemy(GameSprite):
    def update(self):
        self.rect.y += self.speed
        global lost
        if self.rect.y > win_height:
            self.rect.x = randint(80, win_width - 80)
            self.rect.y = 0
            lost = lost + 1



    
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
for i in range (1, 6):
    monster = Enemy(img_enemy, randint(80, win_width - 80), -40, 80, 50, randint(1, 5))
    monster1 = Enemy(img_enemy2, randint(80, win_width - 80), -40, 80, 50, randint(1, 5))
    monster2 = Enemy(img_enemy3, randint(80, win_width - 80), -40, 80, 50, randint(1, 5))
    monster3 = Enemy(img_enemy4, randint(80, win_width - 80), -40, 80, 50, randint(1, 5))
    monsters.add(monster, monster1, monster2, monster3)

bullets = sprite.Group()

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

        text = font2.render('Score: ' +  str(score), 1, (255, 255, 255))
        window.blit(text, (10, 20))

        text_lose = font2.render('Missed: ' + str(lost), 1, (255, 255, 255))
        window.blit(text_lose, (10, 50))

        ship.update()
        monsters.update()
        bullets.update()

        ship.reset()
        monsters.draw(window)
        bullets.draw(window)

        collides = sprite.groupcollide(monsters, bullets, True, True)
        for c in collides:
            score = score + 1
            monster = Enemy(img_enemy, randint(80, win_width - 80), -40, 80, 50, randint(1, 5))
            monster1 = Enemy(img_enemy2, randint(80, win_width - 80), -40, 80, 50, randint(1, 5))
            monster2 = Enemy(img_enemy3, randint(80, win_width - 80), -40, 80, 50, randint(1, 5))
            monster3 = Enemy(img_enemy4, randint(80, win_width - 80), -40, 80, 50, randint(1, 5))
            monsters.add(monster, monster1, monster2, monster3)

        if sprite.spritecollide(ship, monsters, False) or lost >= max_lost:
            finish = True
            window.blit(lose, (200, 200))    

        if score >= goal:
            finish = True
            window.blit(win, (200, 200)) 

        display.update()

    time.delay(50)