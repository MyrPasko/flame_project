"""Animation registry for flame_project.

This module maintains a registry of all available animations.
To add a new animation:
1. Create a new file in this directory (e.g., waves.py)
2. Implement a class inheriting from BaseAnimation
3. Import and register it in ANIMATIONS dict below
"""

from flame_project.animations.fire import FireAnimation

# Animation registry: maps CLI names to animation classes
ANIMATIONS = {
    "fire": FireAnimation,
}


def get_animation(name):
    """Get animation class by name.

    Args:
        name: Animation name (e.g., 'fire')

    Returns:
        Animation class or None if not found
    """
    return ANIMATIONS.get(name.lower())


def list_animations():
    """Get list of available animation names.

    Returns:
        List of animation names
    """
    return sorted(ANIMATIONS.keys())
