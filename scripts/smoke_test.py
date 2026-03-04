import os
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

import sys
from pathlib import Path

import pygame

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from main import Game


def run_smoke_test(frames=10):
    game = Game()
    dt = 1 / 60
    for _ in range(frames):
        game.handle_input(dt)
        game.update(dt)
        game.draw_background()
        game.draw_player()
        for enemy in game.enemies:
            enemy.draw(game.screen)
        game.draw_ui()
    pygame.quit()
    return int(game.score) >= 0


if __name__ == "__main__":
    ok = run_smoke_test()
    print("SMOKE_TEST_PASS" if ok else "SMOKE_TEST_FAIL")
