import pygame
import random
import math
import sys

pygame.init()

# 游戏窗口
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("简易水果忍者")

clock = pygame.time.Clock()

# 颜色
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 60, 60)
BG = (25, 35, 65)

font = pygame.font.SysFont("simhei", 32)
big_font = pygame.font.SysFont("simhei", 55)

# 游戏数据
score = 0
lives = 3
game_over = False

fruits = []
particles = []
trail = []

FRUIT_COLORS = [
    (255, 60, 60),
    (255, 180, 30),
    (80, 220, 100),
    (255, 100, 180),
    (80, 180, 255)
]


class Fruit:
    def __init__(self):
        self.x = random.randint(80, WIDTH - 80)
        self.y = HEIGHT + 30
        self.vx = random.uniform(-3, 3)
        self.vy = random.uniform(-14, -9)
        self.radius = 25
        self.bomb = random.random() < 0.15
        self.color = BLACK if self.bomb else random.choice(FRUIT_COLORS)
        self.sliced = False

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.vy += 0.35

    def draw(self):
        pygame.draw.circle(
            screen, self.color,
            (int(self.x), int(self.y)), self.radius
        )

        if self.bomb:
            pygame.draw.circle(
                screen, RED,
                (int(self.x), int(self.y)), 8
            )
        else:
            pygame.draw.circle(
                screen, WHITE,
                (int(self.x - 8), int(self.y - 8)), 5
            )

    def hit(self, x, y):
        distance = math.hypot(self.x - x, self.y - y)
        return distance < self.radius + 10


def create_particles(x, y, color):
    for _ in range(12):
        particles.append({
            "x": x,
            "y": y,
            "vx": random.uniform(-5, 5),
            "vy": random.uniform(-5, 5),
            "life": 30,
            "color": color
        })


def update_particles():
    for p in particles[:]:
        p["x"] += p["vx"]
        p["y"] += p["vy"]
        p["life"] -= 1

        pygame.draw.circle(
            screen,
            p["color"],
            (int(p["x"]), int(p["y"])),
            4
        )

        if p["life"] <= 0:
            particles.remove(p)


def draw_text(text, font, color, x, y):
    image = font.render(text, True, color)
    screen.blit(image, (x, y))


def reset_game():
    global score, lives, game_over
    score = 0
    lives = 3
    game_over = False
    fruits.clear()
    particles.clear()
    trail.clear()


# 游戏循环
SPAWN_EVENT = pygame.USEREVENT + 1
pygame.time.set_timer(SPAWN_EVENT, 900)

running = True

while running:
    clock.tick(60)

    mouse_x, mouse_y = pygame.mouse.get_pos()

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == SPAWN_EVENT and not game_over:
            fruits.append(Fruit())

        if event.type == pygame.MOUSEBUTTONDOWN:
            trail.clear()

        if event.type == pygame.MOUSEBUTTONUP:
            trail.clear()

        if event.type == pygame.KEYDOWN:
            if game_over and event.key == pygame.K_SPACE:
                reset_game()

    # 背景
    screen.fill(BG)

    if not game_over:

        # 鼠标切水果
        if pygame.mouse.get_pressed()[0]:
            trail.append((mouse_x, mouse_y))

            for fruit in fruits[:]:
                if fruit.hit(mouse_x, mouse_y):
                    if fruit.bomb:
                        game_over = True
                    else:
                        score += 10
                        create_particles(
                            fruit.x, fruit.y, fruit.color
                        )

                    fruits.remove(fruit)

        # 更新水果
        for fruit in fruits[:]:
            fruit.update()
            fruit.draw()

            # 水果掉出屏幕
            if fruit.y > HEIGHT + 40:
                if not fruit.bomb:
                    lives -= 1

                fruits.remove(fruit)

                if lives <= 0:
                    game_over = True

        # 粒子效果
        update_particles()

        # 鼠标轨迹
        if len(trail) > 1:
            pygame.draw.lines(
                screen, WHITE, False, trail, 5
            )

        if len(trail) > 15:
            trail.pop(0)

        # 分数和生命
        draw_text(f"分数: {score}", font, WHITE, 20, 20)
        draw_text(f"生命: {'♥ ' * lives}", font, RED, 20, 60)

    else:
        # 游戏结束
        draw_text(
            "游戏结束！",
            big_font, RED, 260, 200
        )

        draw_text(
            f"最终分数: {score}",
            font, WHITE, 300, 290
        )

        draw_text(
            "按 SPACE 重新开始",
            font, WHITE, 245, 360
        )

    pygame.display.flip()

pygame.quit()
sys.exit()
