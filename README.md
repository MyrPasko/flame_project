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

## Installation

### Option 1: Direct execution (development)
```bash
python -m flame_project fire
```

### Option 2: Install as package (recommended)
```bash
pip install -e .
flame_project fire
```

## Usage

### Run animations

```bash
# Using module execution
python -m flame_project fire

# Using installed console script
flame_project fire
```

### List available animations

```bash
flame_project --list
```

### Get help

```bash
flame_project --help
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
- Gradient coloring (dark red → orange → yellow)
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
python -m flame_project fire

# Test installed package
pip install -e .
flame_project fire
flame_project --list
```

## Troubleshooting

**Colors not displaying correctly**
- Ensure terminal supports 256-color ANSI mode

**Slow performance or flickering**
- Terminal size affects performance
- Try reducing terminal dimensions
- Adjust FPS in animation configuration

**Animation doesn't fit screen**
- Automatically adapts to terminal size
- Maximize terminal window for best experience
