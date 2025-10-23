# Console Flame Animation

A simple console application that displays an animated flame effect in the terminal.

## Features

- Real-time fire simulation using particle propagation algorithm
- Gradient color rendering (red → orange → yellow)
- Adaptive terminal size detection
- Smooth 30 FPS animation
- Clean keyboard interrupt handling

## Requirements

- Python 3.7+
- Terminal with ANSI color support (standard on macOS/Linux)

## Usage

Run the application:

```bash
python flame.py
```

Or make it executable:

```bash
chmod +x flame.py
./flame.py
```

Press `Ctrl+C` to exit.

## How It Works

The flame animation uses a bottom-up heat propagation algorithm:

1. Heat is generated at the bottom (fuel source)
2. Heat propagates upward with decay and randomization
3. Horizontal drift creates realistic flicker effect
4. Intensity values are mapped to colored characters

## Technical Details

- **Algorithm**: Cellular automata-based fire simulation
- **Rendering**: ANSI 256-color escape sequences
- **Characters**: Unicode block elements (░▒▓█)
- **Performance**: Adaptive to terminal size with percentage-based scaling
- **Frame Rate**: 15 FPS with consistent timing

## Configuration

You can modify the following parameters in `flame.py`:

- **Height percentage**: `term_height * 0.7` - Controls flame height as percentage of terminal (flame.py:143)
- **Width**: Full terminal width (flame.py:145)
- **Animation FPS**: `ANIMATION_FPS = 15` - Frame rate control (flame.py:138-139)
- **Intensity thresholds and colors**: `_get_colored_char()` method (flame.py:81-113)

## Troubleshooting

**Issue**: Colors not displaying correctly

- Solution: Ensure your terminal supports 256-color mode

**Issue**: Flickering or slow performance

- Solution: Reduce flame dimensions or increase frame_delay

**Issue**: Flame doesn't fit on screen

- Solution: Terminal size is detected automatically; try maximizing your terminal window
