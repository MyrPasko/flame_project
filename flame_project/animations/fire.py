"""Fire animation using cellular automata-based flame simulation."""

import random
import sys
import time

from flame_project.animations.base import BaseAnimation
from flame_project.utils.terminal import get_terminal_size


PALETTES = {
    "hot": [
        (20, 52),
        (35, 88),
        (50, 124),
        (65, 202),
        (80, 214),
        (96, 226),
    ],
    "cold": [
        (20, 17),
        (35, 18),
        (50, 19),
        (65, 27),
        (80, 39),
        (96, 51),
    ],
    "cuprum": [
        (20, 22),
        (35, 28),
        (50, 34),
        (65, 40),
        (80, 82),
        (96, 120),
    ],
}

PALETTE_ALIASES = {
    "warm": "hot",
    "blue": "cold",
    "green": "cuprum",
}


def get_palette_names():
    """Return supported flame palette names."""
    return sorted(PALETTES.keys())


def normalize_palette_name(name):
    """Resolve palette aliases to their canonical names."""
    lowered = name.lower()
    return PALETTE_ALIASES.get(lowered, lowered)


class FlameBuffer:
    """Manages the 2D flame intensity buffer and fire simulation."""

    def __init__(self, width, height, palette_name="hot"):
        self.width = width
        self.height = height
        self.palette_name = palette_name
        self.buffer = [[0 for _ in range(width)] for _ in range(height)]

    def update(self):
        """Apply fire propagation algorithm."""
        # Create temporary buffer to avoid overwriting during update
        new_buffer = [[0 for _ in range(self.width)] for _ in range(self.height)]

        # Start from bottom-up (excluding the last row which is the fuel source)
        for y in range(self.height - 2, -1, -1):
            for x in range(self.width):
                # Apply horizontal drift to source position (read from drifted location)
                drift = random.choice([-1, 0, 1])
                source_x = max(0, min(self.width - 1, x + drift))

                # Get heat from cells below the drifted position
                heat_below = self._get_heat_below(source_x, y)

                # Apply decay with randomization for flicker effect
                # Occasionally create sparks with reduced decay
                if random.random() < 0.10:  # 10% chance for spark
                    decay = random.randint(0, 1)  # Minimal decay for sparks
                else:
                    decay = random.randint(1, 3)
                new_heat = max(0, heat_below - decay)

                # Write to current position (no gaps created)
                new_buffer[y][x] = new_heat

        # Generate heat at the bottom (fuel source)
        for x in range(self.width):
            new_buffer[self.height - 1][x] = random.randint(70, 95)

        # Update buffer
        self.buffer = new_buffer

    def _get_heat_below(self, x, y):
        """Get average heat from cells below current position."""
        if y >= self.height - 1:
            return 0

        heat_sum = 0
        count = 0

        # Sample from cell directly below and adjacent cells
        for dx in [-1, 0, 1]:
            nx = x + dx
            if 0 <= nx < self.width:
                heat_sum += self.buffer[y + 1][nx]
                count += 1

        return heat_sum // count if count > 0 else 0

    def render(self):
        """Convert buffer to colored ASCII representation."""
        lines = []

        for y in range(self.height):
            line = ""
            for x in range(self.width):
                line += self._get_colored_char(self.buffer[y][x])
            lines.append(line)

        return "\n".join(lines)

    def _get_colored_char(self, intensity):
        """Map intensity to a colored character."""
        RESET = "\033[0m"

        if intensity == 0:
            return " "
        elif intensity < 20:
            char = "░"
        elif intensity < 35:
            char = "▒"
        elif intensity < 50:
            char = "▓"
        else:
            char = "█"

        color = self._get_color_code(intensity)
        return f"\033[38;5;{color}m{char}{RESET}"

    def _get_color_code(self, intensity):
        """Map intensity to an ANSI 256-color code for the selected palette."""
        for threshold, color in PALETTES[self.palette_name]:
            if intensity < threshold:
                return color

        return PALETTES[self.palette_name][-1][1]


class FireAnimation(BaseAnimation):
    """Fire animation implementation."""

    def __init__(self, palette="hot"):
        """Initialize fire animation."""
        super().__init__()
        palette = normalize_palette_name(palette)

        if palette not in PALETTES:
            raise ValueError(
                f"Unsupported palette '{palette}'. Available: {', '.join(get_palette_names())}"
            )

        self.palette = palette
        self.fps = 15
        self.frame_delay = 1.0 / self.fps

    def run(self):
        """Run the fire animation loop."""
        # Get terminal size and calculate flame dimensions
        term_width, term_height = get_terminal_size()

        flame_height = max(20, int(term_height * 0.7))
        flame_width = term_width

        # Calculate black space at top
        top_padding = term_height - flame_height - 2  # -2 for status line

        # Center the flame horizontally
        padding_left = max(0, (term_width - flame_width) // 2)

        # Create flame buffer
        flame = FlameBuffer(flame_width, flame_height, palette_name=self.palette)

        # Print header with black space
        title = f"Fire Animation ({self.palette})"
        print(f"{title:^{term_width}}")
        print(f"{'Press Ctrl+C to exit':^{term_width}}")
        print()  # Extra blank line

        # Pre-render empty lines for top padding
        empty_lines = "\n" * top_padding

        while self.running:
            # Move cursor to start position (after header)
            print("\033[3;0H", end="")  # Row 3, Column 0

            # Print black space at top
            print(empty_lines, end="")

            # Update flame simulation
            flame.update()

            # Render with horizontal padding
            output = flame.render()
            lines = output.split("\n")

            # Print each line with padding (no clear screen, just overwrite)
            for line in lines:
                print(" " * padding_left + line + " " * padding_left)

            sys.stdout.flush()

            # Frame timing
            time.sleep(self.frame_delay)

    def cleanup(self):
        """Cleanup after animation ends."""
        super().cleanup()
        print("Fire animation stopped.\n")
