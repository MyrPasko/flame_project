# Flame Project - Console Animations Framework

An extensible console animation framework featuring multiple animation types rendered in the terminal.

## Features

- **Multiple animations**: Fire (more coming soon)
- **CLI-based launching**: Simple command-line interface
- **Extensible architecture**: Easy to add new animations
- **Adaptive terminal sizing**: Automatically adjusts to terminal dimensions
- **Rich color rendering**: ANSI 256-color support
- **Smooth animations**: Configurable frame rates
- **Clean keyboard interrupt handling**: Ctrl+C gracefully exits

## Requirements

- Python 3.7+
- Terminal with ANSI color support (standard on macOS/Linux)
- A Python 3 interpreter available as `python3`

## Installation

### Option 1: Direct execution (recommended)
```bash
python3 -m flame_project fire
```

### Option 2: Install as package (optional)
```bash
make install
./.venv/bin/flame_project fire
```

This uses `pip install -e . --no-build-isolation`, which is more reliable in
restricted or offline environments where `pip` cannot download build
dependencies into an isolated build environment.

If you prefer the manual path:

```bash
python3 -m venv .venv
./.venv/bin/python -m pip install -e . --no-build-isolation
```

## Usage

### Run animations

```bash
# Using module execution
python3 -m flame_project fire

# Use a different flame palette
python3 -m flame_project fire --palette cold
python3 -m flame_project fire --palette cuprum

# Using installed console script
./.venv/bin/flame_project fire

# Or via Make
make run
make hot
make cold
make cuprum
```

### List available animations

```bash
python3 -m flame_project --list

# Or, after installation
./.venv/bin/flame_project --list

# Or via Make
make list
```

### Get help

```bash
python3 -m flame_project --help

# Or, after installation
./.venv/bin/flame_project --help

# Or via Make
make help
```

Press `Ctrl+C` to exit any animation.

## Architecture

```
flame_project/
├── flame_project/              # Main package
│   ├── main.py                 # CLI entry point
│   ├── __main__.py             # Module execution support
│   ├── animations/             # Animation implementations
│   │   ├── base.py             # BaseAnimation abstract class
│   │   ├── fire.py             # Fire animation
│   │   └── __init__.py         # Animation registry
│   └── utils/
│       └── terminal.py         # Terminal utilities
├── setup.py                    # Package configuration
└── pyproject.toml              # Modern Python packaging
```

## Available Animations

### Fire
Real-time fire simulation using cellular automata-based heat propagation:
- Bottom-up heat propagation with decay
- Horizontal drift for realistic flicker
- Multiple palettes: `hot`, `cold`, and `cuprum`
- 15 FPS smooth animation

Configuration parameters in `flame_project/animations/fire.py`:
- FPS: `self.fps = 15` (line 128)
- Heat source intensity: `random.randint(70, 95)` (line 50)
- Spark probability: `0.10` (line 39)

## Adding New Animations

1. Create new file in `flame_project/animations/` (e.g., `waves.py`)
2. Implement class inheriting from `BaseAnimation`:

```python
from flame_project.animations.base import BaseAnimation

class WavesAnimation(BaseAnimation):
    def run(self):
        # Your animation loop here
        while self.running:
            # Update and render animation
            pass
```

3. Register in `flame_project/animations/__init__.py`:

```python
from flame_project.animations.waves import WavesAnimation

ANIMATIONS = {
    "fire": FireAnimation,
    "waves": WavesAnimation,  # Add new animation
}
```

4. Run: `flame_project waves`

## Development

### Project structure
- `flame_project/animations/base.py`: Base class with setup/cleanup hooks
- `flame_project/utils/terminal.py`: Shared terminal utilities
- `flame_project/main.py`: CLI argument parsing and animation launcher

### Running tests
```bash
# Test module execution
python3 -m flame_project fire

# Test installed package
make install
./.venv/bin/flame_project fire
./.venv/bin/flame_project --list
```

## Troubleshooting

**Colors not displaying correctly**
- Ensure terminal supports 256-color ANSI mode

**`python -m flame_project ...` fails with a syntax error**
- Your `python` command is likely Python 2 on this machine
- Use `python3 -m flame_project ...` instead

**`pip install -e .` fails with `externally-managed-environment`**
- Install into a virtual environment instead of the system Python
- Run `python3 -m venv .venv && source .venv/bin/activate`
- Then run `python -m pip install -e .`

**`pip install -e .` fails while trying to download build dependencies**
- This is typical in offline or restricted environments because `pip` creates an isolated build env
- Use `./.venv/bin/python -m pip install -e . --no-build-isolation`
- Or simply run `make install`

**Slow performance or flickering**
- Terminal size affects performance
- Try reducing terminal dimensions
- Adjust FPS in animation configuration

**Animation doesn't fit screen**
- Automatically adapts to terminal size
- Maximize terminal window for best experience
