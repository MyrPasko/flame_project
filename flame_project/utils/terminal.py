"""Terminal utility functions shared across all animations."""

import os


def clear_screen():
    """Clear terminal screen and reset cursor."""
    print("\033[2J\033[H", end="")


def get_terminal_size():
    """Get terminal dimensions with fallback.

    Returns:
        tuple: (columns, lines) terminal dimensions
    """
    try:
        size = os.get_terminal_size()
        return size.columns, size.lines
    except OSError:
        return 80, 24  # Default fallback


def hide_cursor():
    """Hide terminal cursor."""
    print("\033[?25l", end="")


def show_cursor():
    """Show terminal cursor."""
    print("\033[?25h", end="")
