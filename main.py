import json
import math
import random
import sys
from dataclasses import dataclass
from pathlib import Path

import pygame

WIDTH, HEIGHT = 960, 540
FPS = 60

PLAYER_SPEED = 320
BASE_ENEMY_SPEED = 120
ENEMY_SPAWN_INTERVAL = 0.9

BG_COLOR = (12, 10, 26)
GRID_COLOR = (24, 20, 48)
PLAYER_COLOR = (80, 230, 255)
ENEMY_COLOR = (255, 95, 120)
TEXT_COLOR = (235, 240, 255)
ACCENT_COLOR = (180, 255, 110)
SAVE_FILE = Path("save.json")


@dataclass
class Enemy:
    x: float
    y: float
    speed: float
    radius: int
    phase: float

    def update(self, dt: float):
        self.y += self.speed * dt
        self.x += math.sin(self.phase + self.y * 0.015) * 40 * dt

    def draw(self, surface: pygame.Surface):
        pygame.draw.circle(surface, ENEMY_COLOR, (int(self.x), int(self.y)), self.radius)
        pygame.draw.circle(surface, (255, 170, 190), (int(self.x), int(self.y)), max(2, self.radius // 2), 2)


class Game:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption("Neon Drift: Last Signal")
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("consolas", 24)
        self.big_font = pygame.font.SysFont("consolas", 48, bold=True)
        self.small_font = pygame.font.SysFont("consolas", 18)

        self.player = pygame.Rect(WIDTH // 2 - 20, HEIGHT - 80, 40, 40)
        self.enemies: list[Enemy] = []

        self.score = 0.0
        self.best_score = self.load_best_score()
        self.game_over = False
        self.spawn_timer = 0.0
        self.difficulty = 1.0

    def load_best_score(self) -> float:
        try:
            if SAVE_FILE.exists():
                data = json.loads(SAVE_FILE.read_text(encoding="utf-8"))
                return float(data.get("best_score", 0))
        except Exception:
            pass
        return 0.0

    def save_best_score(self):
        try:
            SAVE_FILE.write_text(json.dumps({"best_score": int(self.best_score)}), encoding="utf-8")
        except Exception:
            pass

    def reset(self):
        self.player.x = WIDTH // 2 - self.player.width // 2
        self.player.y = HEIGHT - 80
        self.enemies.clear()
        self.score = 0.0
        self.game_over = False
        self.spawn_timer = 0.0
        self.difficulty = 1.0

    def spawn_enemy(self):
        x = random.randint(30, WIDTH - 30)
        y = -30
        speed = BASE_ENEMY_SPEED + random.uniform(20, 140) * self.difficulty
        radius = random.randint(12, 22)
        phase = random.uniform(0, math.tau)
        self.enemies.append(Enemy(x=x, y=y, speed=speed, radius=radius, phase=phase))

    def handle_input(self, dt: float):
        keys = pygame.key.get_pressed()
        dx = 0
        dy = 0
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            dx -= 1
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            dx += 1
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            dy -= 1
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            dy += 1

        mag = math.hypot(dx, dy)
        if mag > 0:
            dx /= mag
            dy /= mag

        self.player.x += int(dx * PLAYER_SPEED * dt)
        self.player.y += int(dy * PLAYER_SPEED * dt)

        self.player.clamp_ip(pygame.Rect(10, 10, WIDTH - 20, HEIGHT - 20))

    def update(self, dt: float):
        if self.game_over:
            return

        self.score += dt * 10
        self.difficulty = 1.0 + self.score / 150

        self.spawn_timer -= dt
        spawn_gap = max(0.25, ENEMY_SPAWN_INTERVAL / self.difficulty)
        if self.spawn_timer <= 0:
            self.spawn_enemy()
            self.spawn_timer = spawn_gap

        for enemy in self.enemies:
            enemy.update(dt)

        self.enemies = [e for e in self.enemies if e.y < HEIGHT + 30]

        player_center = pygame.Vector2(self.player.centerx, self.player.centery)
        player_radius = self.player.width * 0.42

        for enemy in self.enemies:
            d = player_center.distance_to((enemy.x, enemy.y))
            if d < (player_radius + enemy.radius):
                self.game_over = True
                self.best_score = max(self.best_score, self.score)
                self.save_best_score()
                break

    def draw_background(self):
        self.screen.fill(BG_COLOR)
        for x in range(0, WIDTH, 40):
            pygame.draw.line(self.screen, GRID_COLOR, (x, 0), (x, HEIGHT), 1)
        for y in range(0, HEIGHT, 40):
            pygame.draw.line(self.screen, GRID_COLOR, (0, y), (WIDTH, y), 1)

    def draw_player(self):
        cx, cy = self.player.center
        points = [(cx, cy - 22), (cx - 16, cy + 16), (cx + 16, cy + 16)]
        pygame.draw.polygon(self.screen, PLAYER_COLOR, points)
        pygame.draw.polygon(self.screen, (190, 255, 255), points, 2)

    def draw_ui(self):
        score_text = self.font.render(f"Score: {int(self.score)}", True, TEXT_COLOR)
        best_text = self.small_font.render(f"Best: {int(self.best_score)}", True, ACCENT_COLOR)
        tip_text = self.small_font.render("Move: WASD / Arrows", True, (160, 170, 210))

        self.screen.blit(score_text, (16, 12))
        self.screen.blit(best_text, (16, 42))
        self.screen.blit(tip_text, (WIDTH - 210, 14))

        if self.game_over:
            overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            overlay.fill((5, 0, 10, 150))
            self.screen.blit(overlay, (0, 0))

            title = self.big_font.render("SIGNAL LOST", True, ENEMY_COLOR)
            info = self.font.render("Press R to Restart", True, TEXT_COLOR)
            subtitle = self.small_font.render("Survive as long as possible.", True, (200, 200, 220))

            self.screen.blit(title, title.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 30)))
            self.screen.blit(info, info.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 24)))
            self.screen.blit(subtitle, subtitle.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 56)))

    def run(self):
        while True:
            dt = self.clock.tick(FPS) / 1000.0

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit(0)
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        sys.exit(0)
                    if event.key == pygame.K_r and self.game_over:
                        self.reset()

            self.handle_input(dt)
            self.update(dt)
            self.draw_background()
            self.draw_player()
            for enemy in self.enemies:
                enemy.draw(self.screen)
            self.draw_ui()
            pygame.display.flip()


if __name__ == "__main__":
    Game().run()
