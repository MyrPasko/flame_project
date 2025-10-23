#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Console Flame Animation
Displays an animated flame effect in the terminal using ANSI colors.
"""

import os
import sys
import time
import random


class FlameBuffer:
    """Manages the 2D flame intensity buffer and fire simulation."""

    def __init__(self, width, height):
        self.width = width
        self.height = height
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
                intensity = self.buffer[y][x]
                line += self._get_colored_char(intensity)
            lines.append(line)

        return "\n".join(lines)

    def _get_colored_char(self, intensity):
        """Map intensity to colored character."""
        # ANSI color codes
        RESET = "\033[0m"

        if intensity == 0:
            return " "
        elif intensity < 20:
            # Dark red, dim char
            char = "░"
            color = "\033[38;5;52m"  # Dark red
        elif intensity < 35:
            # Red
            char = "▒"
            color = "\033[38;5;88m"  # Medium dark red
        elif intensity < 50:
            # Bright red
            char = "▓"
            color = "\033[38;5;124m"  # Red
        elif intensity < 65:
            # Orange-red
            char = "█"
            color = "\033[38;5;202m"  # Orange-red
        elif intensity < 80:
            # Orange-yellow
            char = "█"
            color = "\033[38;5;214m"  # Orange-yellow
        else:
            # Yellow-white (hottest)
            char = "█"
            color = "\033[38;5;226m"  # Yellow

        return f"{color}{char}{RESET}"


def clear_screen():
    """Clear terminal screen and reset cursor."""
    print("\033[2J\033[H", end="")


def get_terminal_size():
    """Get terminal dimensions with fallback."""
    try:
        size = os.get_terminal_size()
        return size.columns, size.lines
    except OSError:
        return 80, 24  # Default fallback


def main():
    """Main animation loop."""
    try:
        # Get terminal size and calculate flame dimensions
        term_width, term_height = get_terminal_size()

        # Adjustable animation speed (lower = slower, higher = faster)
        # Default: 15 FPS for smooth animation without being too fast
        ANIMATION_FPS = 15
        frame_delay = 1.0 / ANIMATION_FPS

        # Calculate flame dimensions based on terminal size
        # Use 70% of terminal height for flame, rest is black space at top
        flame_height = max(20, int(term_height * 0.7))
        # Use 100% of terminal width for flame
        flame_width = term_width

        # Calculate black space at top
        top_padding = term_height - flame_height - 2  # -2 for status line

        # Center the flame horizontally
        padding_left = max(0, (term_width - flame_width) // 2)

        # Clear screen once and hide cursor
        clear_screen()
        print("\033[?25l", end="")
        sys.stdout.flush()

        # Create flame buffer
        flame = FlameBuffer(flame_width, flame_height)

        # Print header with black space
        print(f"{'Fire Animation':^{term_width}}")
        print(f"{'Press Ctrl+C to exit':^{term_width}}")
        print()  # Extra blank line

        # Pre-render empty lines for top padding
        empty_lines = "\n" * top_padding

        while True:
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
            time.sleep(frame_delay)

    except KeyboardInterrupt:
        # Clean exit on Ctrl+C
        pass
    finally:
        # Show cursor and clear screen
        print("\033[?25h", end="")
        clear_screen()
        print("Flame animation stopped.\n")


if __name__ == "__main__":
    main()
