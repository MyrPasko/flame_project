"""CLI entry point for flame_project animations."""

import sys

from flame_project.animations import get_animation, list_animations
from flame_project.animations.fire import get_palette_names, normalize_palette_name


def print_usage():
    """Print usage information."""
    available = ", ".join(list_animations())
    palettes = ", ".join(get_palette_names())
    usage = f"""
Usage: flame_project <animation> [options]

Available animations:
  {available}

Options:
  --list, -l             List all available animations
  --help, -h             Show this help message
  --palette, -p <name>   Fire palette: {palettes}

Examples:
  flame_project fire
  flame_project fire --palette cold
  python3 -m flame_project fire
"""
    print(usage)


def parse_options(args):
    """Parse supported CLI options."""
    palette = "hot"
    index = 0

    while index < len(args):
        arg = args[index]
        if arg in ("--palette", "-p"):
            if index + 1 >= len(args):
                print("Error: Missing value for --palette.")
                sys.exit(1)

            palette = normalize_palette_name(args[index + 1])
            index += 2
            continue

        print(f"Error: Unknown option '{arg}'")
        print_usage()
        sys.exit(1)

    return {"palette": palette}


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

    options = parse_options(sys.argv[2:])

    # Create and execute animation
    if animation_name == "fire":
        animation = animation_class(palette=options["palette"])
    else:
        animation = animation_class()
    animation.execute()


if __name__ == "__main__":
    main()
