# PM GAME

PM GAME is a modular Python projection-mapping game suite that uses a webcam and color detection for interaction.

The app launches from a single menu and auto-discovers game modules from the `games/` folder.

## What This Codebase Is

- A desktop game suite built with Python + Pygame.
- Uses OpenCV-based color recognition from a camera feed.
- Organized as reusable modules for launcher, UI, color detection, and games.

## Main Components

- `launcher.py`: Main entry point and module discovery launcher.
- `color_detection/`: Shared color recognition engine.
- `games/tic_tac_toe/`: Camera-driven tic-tac-toe module.
- `games/mapping/`: Live camera mapping and icon/path interaction module.
- `ui/`: Shared UI components, themes, and animations.

## Requirements

- Python 3.8+
- Webcam (recommended for all interactive features)
- Dependencies in `requirements.txt`:
  - pygame
  - numpy
  - opencv-python

## Quick Start

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python launcher.py
```

## How It Works

1. `launcher.py` scans `games/` for Python modules.
2. Each game module exposes a standard `module` object with `name`, `description`, and `run()`.
3. Selected game opens and uses shared systems (UI and/or color detection).

## Repo Structure (Basic)

```text
PM GAME/
    launcher.py
    requirements.txt
    color_detection/
    games/
        mapping/
        tic_tac_toe/
    ui/
    docs/
```

## Notes

- Additional technical docs are available under each module's `docs/` folder.
- Use `test_camera.bat` for a quick Windows camera check.
