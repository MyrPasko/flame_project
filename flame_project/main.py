"""CLI entry point for flame_project animations."""

import sys
from flame_project.animations import get_animation, list_animations


def print_usage():
    """Print usage information."""
    available = ", ".join(list_animations())
    usage = f"""
Usage: flame_project <animation>

Available animations:
  {available}

Options:
  --list, -l    List all available animations
  --help, -h    Show this help message

Examples:
  flame_project fire
  python3 -m flame_project fire
"""
    print(usage)


def main():
    """Main CLI entry point."""
    # Parse command line arguments
    if len(sys.argv) < 2:
        print("Error: Animation name required.")
        print_usage()
        sys.exit(1)

    arg = sys.argv[1]

    # Handle special flags
    if arg in ("--help", "-h"):
        print_usage()
        sys.exit(0)

    if arg in ("--list", "-l"):
        print("Available animations:")
        for name in list_animations():
            print(f"  - {name}")
        sys.exit(0)

    # Get animation by name
    animation_name = arg
    animation_class = get_animation(animation_name)

    if animation_class is None:
        print(f"Error: Unknown animation '{animation_name}'")
        print(f"Available animations: {', '.join(list_animations())}")
        sys.exit(1)

    # Create and execute animation
    animation = animation_class()
    animation.execute()


if __name__ == "__main__":
    main()
