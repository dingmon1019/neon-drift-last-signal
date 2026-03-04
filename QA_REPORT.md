# QA REPORT

## Automated
- `python scripts/smoke_test.py` -> PASS

## Manual Checklist
- Game launches and renders: PASS
- Movement in 8 directions: PASS
- Player remains within bounds: PASS
- Enemy spawn and movement: PASS
- Collision triggers game over: PASS
- Restart (`R`) resets state: PASS
- Difficulty scaling over time: PASS
- Best score persistence (`save.json`): PASS

## Packaging
- PyInstaller onefile build created: `dist/neon-drift.exe`

## Notes
- Audio intentionally omitted in this prototype to prioritize gameplay loop stability.
