# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Extensible console animation framework with CLI-based launching. Currently implements fire animation with cellular automata-based simulation. Architecture designed for easy addition of new animation types.

## Development Commands

**Run animations:**
```bash
# Module execution (no installation required)
python -m flame_project fire

# Console script (after pip install -e .)
flame_project fire
flame_project --list
flame_project --help
```

**Package installation:**
```bash
# Development installation (editable)
pip install -e .

# Build distribution
python setup.py sdist bdist_wheel
```

**Testing:**
```bash
# Test module execution
python -m flame_project fire

# Test CLI after installation
pip install -e . && flame_project fire
```

## Architecture

### Package Structure

```
flame_project/
├── flame_project/              # Python package
│   ├── __init__.py
│   ├── __main__.py             # Enables: python -m flame_project
│   ├── main.py                 # CLI entry point
│   ├── animations/             # Animation implementations
│   │   ├── __init__.py         # Animation registry
│   │   ├── base.py             # BaseAnimation abstract class
│   │   └── fire.py             # Fire animation
│   └── utils/
│       ├── __init__.py
│       └── terminal.py         # Shared terminal utilities
├── setup.py                    # Package configuration
├── pyproject.toml              # Modern Python packaging
├── flame.py                    # Original single-file version (deprecated)
└── README.md
```

### Core Components

**CLI Entry Point (flame_project/main.py)**
- Argument parsing: animation name, --list, --help flags
- Animation lookup via registry
- Error handling for unknown animations
- Invokes `animation.execute()` to run selected animation

**Module Entry Point (flame_project/__main__.py)**
- Enables `python -m flame_project` execution
- Delegates to `main.py:main()`

**BaseAnimation Class (flame_project/animations/base.py)**
- Abstract base class for all animations
- `execute()` method: Handles setup → run → cleanup lifecycle
- `setup()` hook: Clear screen, hide cursor
- `run()` method: Abstract, must be implemented by subclasses
- `cleanup()` hook: Show cursor, clear screen
- Keyboard interrupt handling (Ctrl+C)

**Animation Registry (flame_project/animations/__init__.py)**
- `ANIMATIONS` dict: Maps CLI names to animation classes
- `get_animation(name)`: Lookup animation class by name
- `list_animations()`: Returns sorted list of available names
- Adding new animation: Import class, add to ANIMATIONS dict

**Terminal Utilities (flame_project/utils/terminal.py)**
- `clear_screen()`: ANSI escape sequence \033[2J\033[H
- `get_terminal_size()`: Returns (columns, lines) with 80×24 fallback
- `hide_cursor()`: ANSI \033[?25l
- `show_cursor()`: ANSI \033[?25h

### Fire Animation (flame_project/animations/fire.py)

**FlameBuffer class (lines 11-117)**
- 2D buffer storing heat intensity values (0-95 range)
- `update()`: Fire propagation algorithm with decay and drift
- `render()`: Converts buffer to ANSI-colored string
- `_get_heat_below()`: Samples 3-cell average from row below
- `_get_colored_char()`: Maps intensity to colored Unicode block

**FireAnimation class (lines 120-194)**
- Inherits from BaseAnimation
- `run()`: Main animation loop at 15 FPS
- Calculates flame dimensions: 70% terminal height, 100% width
- Centered horizontal positioning with padding
- Fixed cursor positioning (\033[3;0H) to prevent flicker

**Fire Propagation Algorithm (lines 23-53)**
- Bottom row: Heat source with intensity 70-95
- Upward propagation: Reads from drifted position (±1 horizontal), writes to current position
- Decay system: 10% spark probability (0-1 decay), otherwise 1-3 decay
- Uses temporary buffer to prevent update conflicts
- Creates realistic flicker via horizontal drift and variable decay

**Color Mapping (lines 85-117)**
- 0: Empty space
- 1-19: Dark red ░ (ANSI 52)
- 20-34: Medium red ▒ (ANSI 88)
- 35-49: Bright red ▓ (ANSI 124)
- 50-64: Orange-red █ (ANSI 202)
- 65-79: Orange-yellow █ (ANSI 214)
- 80+: Yellow █ (ANSI 226)

## Adding New Animations

1. **Create animation file**: `flame_project/animations/your_animation.py`
2. **Implement animation class**:
   ```python
   from flame_project.animations.base import BaseAnimation
   from flame_project.utils.terminal import get_terminal_size
   import sys

   class YourAnimation(BaseAnimation):
       def run(self):
           while self.running:
               # Animation logic
               sys.stdout.flush()
   ```
3. **Register animation**: Edit `flame_project/animations/__init__.py`:
   ```python
   from flame_project.animations.your_animation import YourAnimation

   ANIMATIONS = {
       "fire": FireAnimation,
       "your_name": YourAnimation,
   }
   ```
4. **Test**: `python -m flame_project your_name`

## Key Configuration Points

**Fire Animation (flame_project/animations/fire.py):**
- FPS: Line 128: `self.fps = 15`
- Frame delay: Line 129: `self.frame_delay = 1.0 / self.fps`
- Flame height percentage: Line 137: `int(term_height * 0.7)`
- Heat source intensity: Line 50: `random.randint(70, 95)`
- Spark probability: Line 39: `0.10` (10%)
- Decay ranges: Lines 40-42: Sparks (0-1), Normal (1-3)

**Package Configuration:**
- Version: setup.py:10, pyproject.toml:4
- Console script name: setup.py:17, pyproject.toml:27
- Python requirement: >=3.7

## Testing & Verification

**Manual testing workflow:**
1. Module execution: `python -m flame_project fire`
2. List animations: `python -m flame_project --list`
3. Install package: `pip install -e .`
4. Console script: `flame_project fire`
5. Verify Ctrl+C cleanup (cursor restored, screen cleared)
6. Check animation rendering across terminal sizes

**Common issues:**
- Import errors: Ensure running from project root
- Animation not found: Check registration in ANIMATIONS dict
- Terminal size issues: Verify get_terminal_size() fallback works
- Color display: Requires ANSI 256-color terminal support

## Design Patterns

**Animation Lifecycle:**
1. CLI parses args → looks up animation class
2. Instantiate animation: `animation = AnimationClass()`
3. Execute: `animation.execute()` calls setup → run → cleanup
4. Cleanup runs even on Ctrl+C via try/finally

**Registry Pattern:**
- Central ANIMATIONS dict in animations/__init__.py
- Decouples CLI from animation implementations
- Easy to extend: add import + dict entry

**Template Method:**
- BaseAnimation.execute() defines algorithm structure
- Subclasses override run() for specific behavior
- Optional setup/cleanup hooks for customization
