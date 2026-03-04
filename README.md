# Neon Drift: Last Signal

A fast arcade survival prototype built with **Python + Pygame**.

You pilot a small neon ship and dodge incoming signal fragments. The longer you survive, the game gets faster and denser.

## Features
- Player movement (WASD / Arrow keys)
- Shooting combat (`Space`) with enemy takedown score bonus
- Enemy obstacle spawning with sine-wave drift
- Difficulty scaling over time
- Score + best score tracking
- Collision-based game over
- Restart flow (`R` key)

## Controls
- Move: `WASD` or Arrow Keys
- Shoot: `Space`
- Restart (after game over): `R`
- Quit: `ESC`

## Run (Dev)
```bash
python -m venv .venv
.venv\\Scripts\\activate
pip install -r requirements.txt
python main.py
```

## Build executable (Windows)
```bash
pip install pyinstaller
pyinstaller --noconfirm --onefile --windowed --name neon-drift main.py
```
Executable output:
- `dist/neon-drift.exe`

## Project Structure
```
/game-project
  /assets
  /scripts
  /scenes
  /audio
  /ui
  main.py
  README.md
  LICENSE
  requirements.txt
  .gitignore
```

## Roadmap (Steam-ready direction)
- Add weapon + risk/reward score multipliers
- Add multiple enemy classes and bosses
- Add upgrade meta-progression
- Add gamepad support and settings UI
- Add OST/SFX + particles + post-processing
- Add achievements and leaderboard
