# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Console-based flame animation built with Python, using ANSI escape sequences for color rendering and a cellular automata-based fire propagation algorithm.

## Development Commands

**Run the application:**
```bash
python3 flame.py
# or
chmod +x flame.py && ./flame.py
```

**Exit:** Press `Ctrl+C`

## Architecture

### Core Components

**FlameBuffer class (flame.py:14-117)**
- Manages 2D intensity buffer representing heat values (0-95 range)
- Implements bottom-up heat propagation algorithm with decay
- Renders buffer to ANSI-colored Unicode block characters (░▒▓█)
- Color mapping: Dark red (52) → Red (88/124) → Orange (202/214) → Yellow (226)

**Fire Propagation Algorithm (flame.py:22-53)**
- Heat sources generated at bottom row (70-95 intensity)
- Upward propagation with horizontal drift (-1, 0, 1)
- Decay system: 10% spark probability (0-1 decay), otherwise 1-3 decay
- Uses temporary buffer to prevent update conflicts
- Samples 3-cell average from row below for heat transfer

**Rendering System**
- Terminal size detection with fallback (80×24)
- Adaptive dimensions: 70% terminal height × 100% width
- Fixed cursor positioning to avoid flicker (flame.py:175)
- 15 FPS frame rate with consistent timing (flame.py:142-143)

## Key Configuration Points

All values in `flame.py`:

- **Flame height percentage:** Line 147: `int(term_height * 0.7)`
- **Animation FPS:** Line 142: `ANIMATION_FPS = 15`
- **Heat source intensity:** Line 50: `random.randint(70, 95)`
- **Spark probability:** Line 39: `0.10` (10% chance)
- **Decay ranges:** Lines 40-42: Sparks (0-1), Normal (1-3)
- **Color thresholds:** Lines 92-115 in `_get_colored_char()`

## Algorithm Behavior

**Heat propagation** reads from drifted source position (line 32) but writes to current position (line 46), preventing gaps while creating horizontal flicker effect.

**Intensity thresholds** create gradient effect:
- 0: Empty space
- 1-19: Dark red ░
- 20-34: Medium red ▒
- 35-49: Bright red ▓
- 50-64: Orange-red █
- 65-79: Orange-yellow █
- 80+: Yellow-white █

## Testing & Verification

No automated tests. Manual testing involves:
- Running on various terminal sizes
- Verifying color display (requires 256-color ANSI support)
- Performance check (should maintain 15 FPS)
- Keyboard interrupt handling (Ctrl+C cleanup)
