"""Futuristic arcade shooter built with pygame.

Controls remain unchanged: left/right arrows to move, Space to fire.
"""
from pygame import *
from random import randint
from time import time as timer  # dipakai untuk fitur reload
from pathlib import Path


ASSET_DIR = Path(__file__).resolve().parent / "assets"
img_hero = str(ASSET_DIR / "rocket.xpm")
img_enemy = str(ASSET_DIR / "ufo.xpm")
img_bullet = str(ASSET_DIR / "bullet.xpm")
img_ast = str(ASSET_DIR / "asteroid.xpm")

score = 0
lost = 0
goal = 10
max_lost = 3
life = 3

win_width = 800
win_height = 600
FPS = 60

init()
font.init()
font_title = font.Font(None, 76)
font2 = font.Font(None, 32)
font_small = font.Font(None, 24)


def load_sprite(path, size, fallback_color):
    """Load a repository sprite and scale it; draw a fallback if missing."""
    try:
        return transform.smoothscale(image.load(path).convert_alpha(), size)
    except (error, FileNotFoundError):
        surface = Surface(size, SRCALPHA)
        draw.polygon(surface, fallback_color, [(size[0] // 2, 0), (size[0], size[1]), (0, size[1])])
        return surface


class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        super().__init__()
        self.image = load_sprite(player_image, (size_x, size_y), (70, 220, 255, 255))
        self.speed = player_speed
        self.rect = self.image.get_rect(topleft=(player_x, player_y))

    def reset(self):
        window.blit(self.image, self.rect)


class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < win_width - self.rect.width - 5:
            self.rect.x += self.speed

    def fire(self):
        bullet = Bullet(img_bullet, self.rect.centerx - 6, self.rect.top - 18, 12, 24, -12)
        bullets.add(bullet)


class Enemy(GameSprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed, asteroid=False):
        super().__init__(player_image, player_x, player_y, size_x, size_y, player_speed)
        self.asteroid = asteroid
        self.drift = randint(-1, 1) if asteroid else 0

    def update(self):
        self.rect.y += self.speed
        if self.asteroid:
            self.rect.x += self.drift
            if self.rect.left < 0 or self.rect.right > win_width:
                self.drift *= -1
        if self.rect.top > win_height:
            global lost
            lost += 1
            self.respawn()

    def respawn(self):
        self.rect.x = randint(25, win_width - self.rect.width - 25)
        self.rect.y = randint(-180, -45)
        self.speed = randint(2, 5) if not self.asteroid else randint(2, 6)


class Bullet(GameSprite):
    def update(self):
        self.rect.y += self.speed
        if self.rect.bottom < 0:
            self.kill()


window = display.set_mode((win_width, win_height))
display.set_caption("NEON FRONTIER | Space Defense")
clock = time.Clock()

# Keep the existing audio setup unchanged; audio files can be added later.
mixer.init()
mixer.music.load('space.ogg')
mixer.music.play()
fire_sound = mixer.Sound('fire.ogg')

ship = Player(img_hero, win_width // 2 - 30, win_height - 105, 60, 76, 9)
monsters = sprite.Group()
for i in range(5):
    monsters.add(Enemy(img_enemy, randint(25, win_width - 85), randint(-450, -45), 60, 45, randint(2, 5)))

asteroids = sprite.Group()
for i in range(2):
    asteroids.add(Enemy(img_ast, randint(30, win_width - 70), randint(-600, -80), 42, 42, randint(2, 6), asteroid=True))

bullets = sprite.Group()
finish = False
run = True
rel_time = False
num_fire = 0
last_time = 0
finish_time = 0
last_hit_time = 0
stars = [(randint(0, win_width), randint(0, win_height), randint(1, 3)) for _ in range(100)]


def draw_background():
    """Draw a dark neon starfield instead of loading a background image."""
    window.fill((5, 8, 24))
    for y in range(0, win_height, 4):
        shade = 9 + int(13 * y / win_height)
        draw.line(window, (5, 8 + shade // 3, shade), (0, y), (win_width, y))
    for x, y, radius in stars:
        draw.circle(window, (95 + radius * 35, 155 + radius * 25, 255), (x, y), radius)
    # Subtle horizon glow and frame lines.
    draw.line(window, (20, 190, 255), (0, 57), (win_width, 57), 1)
    draw.line(window, (18, 106, 175), (12, win_height - 12), (win_width - 12, win_height - 12), 1)


def draw_hud():
    panel = Surface((win_width, 58), SRCALPHA)
    panel.fill((4, 10, 29, 225))
    window.blit(panel, (0, 0))
    draw.line(window, (30, 204, 255), (0, 57), (win_width, 57), 2)
    window.blit(font2.render(f"SCORE  {score:02d} / {goal}", True, (135, 235, 255)), (20, 17))
    window.blit(font2.render(f"MISSED  {lost} / {max_lost}", True, (255, 190, 125)), (260, 17))
    window.blit(font2.render(f"LIVES  {'◆ ' * life}", True, (255, 100, 160)), (540, 17))
    window.blit(font_small.render("←  →  MOVE     SPACE  FIRE", True, (125, 165, 215)), (win_width - 290, win_height - 32))


def reset_game():
    global score, lost, life, finish, num_fire, rel_time, last_hit_time
    score, lost, life = 0, 0, 3
    finish, num_fire, rel_time, last_hit_time = False, 0, False, 0
    ship.rect.centerx = win_width // 2
    bullets.empty()
    monsters.empty()
    asteroids.empty()
    for _ in range(5):
        monsters.add(Enemy(img_enemy, randint(25, win_width - 85), randint(-450, -45), 60, 45, randint(2, 5)))
    for _ in range(2):
        asteroids.add(Enemy(img_ast, randint(30, win_width - 70), randint(-600, -80), 42, 42, randint(2, 6), asteroid=True))


while run:
    for e in event.get():
        if e.type == QUIT:
            run = False
        elif e.type == KEYDOWN and e.key == K_SPACE and not finish:
            if num_fire < 5 and not rel_time:
                num_fire += 1
                fire_sound.play()
                ship.fire()
                if num_fire >= 5:
                    last_time = timer()
                    rel_time = True

    if not run:
        break

    draw_background()
    if not finish:
        ship.update()
        monsters.update()
        asteroids.update()
        bullets.update()

        hits = sprite.groupcollide(monsters, bullets, False, True)
        for monster in hits:
            score += 1
            monster.respawn()

        # Short hit cooldown prevents one overlap from removing all lives.
        collisions = sprite.spritecollide(ship, monsters, False) + sprite.spritecollide(ship, asteroids, False)
        if collisions and timer() - last_hit_time >= 1.0:
            life -= 1
            last_hit_time = timer()
            for hazard in collisions:
                hazard.respawn()

        if rel_time:
            remaining = 2.5 - (timer() - last_time)
            if remaining <= 0:
                num_fire = 0
                rel_time = False
            else:
                label = font_small.render(f"WEAPON RECHARGING  {remaining:.1f}s", True, (255, 205, 110))
                window.blit(label, label.get_rect(center=(win_width // 2, 78)))

        ship.reset()
        monsters.draw(window)
        asteroids.draw(window)
        bullets.draw(window)
        draw_hud()

        if score >= goal or life <= 0 or lost >= max_lost:
            finish = True
            finish_time = timer()
    else:
        won = score >= goal
        title = font_title.render("SECTOR SECURED" if won else "SIGNAL LOST", True,
                                  (85, 255, 210) if won else (255, 90, 145))
        message = font2.render(f"FINAL SCORE  {score}", True, (220, 240, 255))
        window.blit(title, title.get_rect(center=(win_width // 2, win_height // 2 - 25)))
        window.blit(message, message.get_rect(center=(win_width // 2, win_height // 2 + 35)))
        draw_hud()
        if timer() - finish_time >= 3:
            reset_game()

    display.flip()
    clock.tick(FPS)

quit()
