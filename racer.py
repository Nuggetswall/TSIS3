import pygame
import random
import time

WIDTH = 400
HEIGHT = 600

# Заглушки для картинок на случай, если их нет (чтобы игра не крашилась)
def get_surface(color, size):
    s = pygame.Surface(size)
    s.fill(color)
    return s

class Player(pygame.sprite.Sprite):
    def __init__(self, color_name="Red"):
        super().__init__()
        # В идеале тут загрузка картинки в зависимости от настроек
        self.image = get_surface("blue", (40, 80)) 
        self.rect = self.image.get_rect(midbottom=(WIDTH // 2, HEIGHT - 20))
        self.base_speed = 5
        self.speed = self.base_speed
        
        # Новые атрибуты для бонусов
        self.has_shield = False
        self.nitro_end_time = 0

    def move(self):
        # Логика Нитро
        if time.time() < self.nitro_end_time:
            self.speed = self.base_speed * 2
        else:
            self.speed = self.base_speed

        keys = pygame.key.get_pressed()
        if keys[pygame.K_RIGHT] and self.rect.right < WIDTH:
            self.rect.move_ip(self.speed, 0)
        if keys[pygame.K_LEFT] and self.rect.left > 0:
            self.rect.move_ip(-self.speed, 0)

class MovingEntity(pygame.sprite.Sprite):
    def __init__(self, image, speed):
        super().__init__()
        self.image = image
        self.rect = self.image.get_rect()
        self.speed = speed
        self.generate_pos()

    def generate_pos(self):
        self.rect.left = random.randint(0, WIDTH - self.rect.width)
        self.rect.bottom = random.randint(-200, -50) # Спавн сверху

    def move(self):
        self.rect.move_ip(0, self.speed)
        if self.rect.top > HEIGHT:
            self.generate_pos()

class Enemy(MovingEntity):
    def __init__(self, base_speed):
        super().__init__(get_surface("red", (40, 80)), base_speed)

class Obstacle(MovingEntity):
    def __init__(self):
        # Препятствия (ямы, барьеры)
        super().__init__(get_surface("gray", (60, 20)), speed=3)

class Coin(MovingEntity):
    def __init__(self):
        self.size = random.randint(1, 3)
        img = get_surface("yellow", (10 * self.size, 10 * self.size))
        super().__init__(img, speed=4)

class PowerUp(MovingEntity):
    def __init__(self):
        self.type = random.choice(["nitro", "shield", "repair"])
        colors = {"nitro": "cyan", "shield": "white", "repair": "green"}
        super().__init__(get_surface(colors[self.type], (25, 25)), speed=4)

def run_game(screen, settings):
    clock = pygame.time.Clock()
    
    player = Player(settings['car_color'])
    diff_mult = 1.5 if settings['difficulty'] == "Hard" else 1.0
    
    enemies = pygame.sprite.Group([Enemy(7 * diff_mult) for _ in range(2)])
    obstacles = pygame.sprite.Group([Obstacle()])
    coins = pygame.sprite.Group([Coin() for _ in range(2)])
    powerups = pygame.sprite.Group()
    
    all_sprites = pygame.sprite.Group(player, *enemies, *obstacles, *coins)

    score = 0
    distance = 0
    lives = 1
    running = True

    while running:
        distance += player.speed * 0.01 # Увеличиваем дистанцию
        
        # Увеличение сложности со временем
        if int(distance) % 100 == 0 and distance > 0:
            for e in enemies: e.speed += 0.05
            
        # Случайный спавн бонусов
        if random.randint(1, 500) == 1 and len(powerups) < 1:
            p = PowerUp()
            powerups.add(p)
            all_sprites.add(p)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return None

        player.move()
        for entity in all_sprites:
            if entity != player:
                entity.move()

        # Коллизии с монетами
        hit_coins = pygame.sprite.spritecollide(player, coins, False)
        for c in hit_coins:
            score += c.size * 10
            c.generate_pos()

        # Коллизии с бонусами
        hit_powers = pygame.sprite.spritecollide(player, powerups, True)
        for p in hit_powers:
            if p.type == "nitro": player.nitro_end_time = time.time() + 4
            elif p.type == "shield": player.has_shield = True
            elif p.type == "repair": lives += 1

        # Коллизии с врагами и препятствиями (Авария)
        hazards = pygame.sprite.spritecollide(player, enemies, False) + \
                  pygame.sprite.spritecollide(player, obstacles, False)
        
        if hazards:
            if player.has_shield:
                player.has_shield = False
                hazards[0].generate_pos() # Убираем препятствие
            else:
                lives -= 1
                if lives <= 0:
                    running = False
                else:
                    hazards[0].generate_pos()

        # Отрисовка
        screen.fill((50, 50, 50)) # Дорога
        all_sprites.draw(screen)
        
        # Интерфейс поверх игры
        font = pygame.font.SysFont("Verdana", 20)
        screen.blit(font.render(f"Score: {score}", True, "white"), (10, 10))
        screen.blit(font.render(f"Dist: {int(distance)}m", True, "white"), (10, 35))
        screen.blit(font.render(f"Lives: {lives}", True, "white"), (10, 60))
        if player.has_shield: screen.blit(font.render("SHIELD ACTIVE", True, "cyan"), (10, 85))
        if time.time() < player.nitro_end_time: screen.blit(font.render("NITRO ACTIVE", True, "cyan"), (10, 110))

        pygame.display.flip()
        clock.tick(60)

    return {"score": score + int(distance), "distance": int(distance)}