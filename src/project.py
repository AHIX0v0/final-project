import pygame
import random
import math
import sys
from pathlib import Path


def main():

 pygame.init()
 pygame.mixer.init()

    # Find the assets folder
 BASE_DIR = Path(__file__).resolve().parent.parent
 ASSET_DIR = BASE_DIR / "assets"

    # Load background music
 pygame.mixer.music.load(
        str(ASSET_DIR / "bg song.wav")
 )

 pygame.mixer.music.set_volume(0.3)
 pygame.mixer.music.play(-1)

    # Load sound effects
 slice_sound = pygame.mixer.Sound(
     str(ASSET_DIR / "click.wav")
 )

 bomb_sound = pygame.mixer.Sound(
     str(ASSET_DIR / "explosion.wav")
 )

 WIDTH, HEIGHT = 900, 650
 screen = pygame.display.set_mode((WIDTH, HEIGHT))
 pygame.display.set_caption("Cut The Fish!")

 clock = pygame.time.Clock()


 font = pygame.font.SysFont("simhei", 30)
 big_font = pygame.font.SysFont("simhei", 55)


 BG = (10, 45, 75)
 WHITE = (255, 255, 255)
 RED = (255, 60, 60)
 

 score = 0
 lives = 5
 game_over = False


 fishes = []
 particles = []
 trail = []

 FISH_TYPES = [
    ("🐟", (80, 180, 255)),
    ("🐠", (255, 150, 40)),
    ("🐡", (255, 220, 60)),
    ("🦈", (150, 170, 190)),
    ("🐬", (100, 220, 230)),
    ("🐙", (200, 80, 220))
]



 class Fish:
    def __init__(self):
        self.x = random.randint(80, WIDTH - 80)
        self.y = HEIGHT + 40
        self.vx = random.uniform(-3, 3)
        self.vy = random.uniform(-15, -18)
        self.radius = 30

        self.bomb = random.random() < 0.12

        if self.bomb:
            self.name = "炸弹"
            self.color = (30, 30, 30)
        else:
            self.name, self.color = random.choice(FISH_TYPES)

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.vy += 0.30

    def draw(self):
     if self.bomb:
        pygame.draw.circle(
            screen, (30, 30, 30),
            (int(self.x), int(self.y)), 30
        )

        pygame.draw.circle(
            screen, RED,
            (int(self.x), int(self.y)), 10
        )

     else:
        fish_font = pygame.font.SysFont("segoeuiemoji", 60)

        image = fish_font.render(self.name, True, WHITE)

        rect = image.get_rect(
            center=(int(self.x), int(self.y))
        )

        screen.blit(image, rect)
            

        if self.bomb:
            pygame.draw.circle(
                screen, RED,
                (int(self.x), int(self.y)),
                10
            )
        else:
            pygame.draw.circle(
                screen, WHITE,
                (int(self.x - 8), int(self.y - 8)),
                5
            )

    def hit(self, x, y):
        return math.hypot(
            self.x - x,
            self.y - y
        ) < self.radius + 12


 def create_particles(x, y, color):
    for _ in range(15):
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
    nonlocal score, lives, game_over
    score = 0
    lives = 5
    game_over = False
    fishes.clear()
    particles.clear()
    trail.clear()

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
            fishes.append(Fish())

        if event.type == pygame.MOUSEBUTTONDOWN:
            trail.clear()

        if event.type == pygame.MOUSEBUTTONUP:
            trail.clear()

        if event.type == pygame.KEYDOWN:
            if game_over and event.key == pygame.K_SPACE:
                reset_game()

    screen.fill(BG)

    # Background bubbles
    for i in range(12):
        x = (i * 97 + pygame.time.get_ticks() // 30) % WIDTH
        y = (i * 71) % HEIGHT

        pygame.draw.circle(
            screen, (30, 85, 115), (x, y), 4
        )

    if not game_over:

        # Mouse slicing
        if pygame.mouse.get_pressed()[0]:
            trail.append((mouse_x, mouse_y))

            for fish in fishes[:]:
                if fish.hit(mouse_x, mouse_y):

                    if fish.bomb:
                        bomb_sound.play()
                        game_over = True
                    
                    else:
                        slice_sound.play()
                        score += 10
                        create_particles(
                            fish.x,
                            fish.y,
                            fish.color
                        )

                    fishes.remove(fish)

        # Update and draw fish
        for fish in fishes[:]:
            fish.update()
            fish.draw()

            if fish.y > HEIGHT + 50:
                if not fish.bomb:
                    lives -= 1

                fishes.remove(fish)

                if lives <= 0:
                    game_over = True

        # Update particles
        update_particles()

        # Draw slicing trail
        if len(trail) > 1:
            pygame.draw.lines(
                screen, WHITE, False, trail, 5
            )

        if len(trail) > 15:
            trail.pop(0)

        # Display score and lives
        draw_text(f"Score: {score}", font, WHITE, 20, 20)
        draw_text(f"Lives: {lives}", font, RED, 20, 60)
        draw_text("Cut The Fish!", font, WHITE, 350, 20)

    else:

        # Game over screen
        draw_text(
            "GAME OVER!",
            big_font, RED, 290, 220
        )

        draw_text(
            f"FINAL SCORE: {score}",
            font, WHITE, 350, 310
        )

        draw_text(
            "SPACE TO RESTART",
            font, WHITE, 300, 380
        )

    # Update the screen every frame
    pygame.display.flip()

 pygame.quit()
 sys.exit()




if __name__ == "__main__":
    main()