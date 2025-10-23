"""Base animation class that all animations inherit from."""

from abc import ABC, abstractmethod
import sys
from flame_project.utils.terminal import clear_screen, show_cursor, hide_cursor


class BaseAnimation(ABC):
    """Abstract base class for all animations."""

    def __init__(self):
        """Initialize base animation."""
        self.running = False

    def setup(self):
        """Setup animation environment (called before run).

        Override this method to perform initialization tasks.
        """
        clear_screen()
        hide_cursor()
        sys.stdout.flush()

    def cleanup(self):
        """Cleanup animation environment (called after run).

        Override this method to perform cleanup tasks.
        """
        show_cursor()
        clear_screen()

    @abstractmethod
    def run(self):
        """Run the animation loop.

        This method must be implemented by all animation subclasses.
        Should contain the main animation loop.
        """
        pass

    def execute(self):
        """Execute the animation with proper setup and cleanup."""
        try:
            self.running = True
            self.setup()
            self.run()
        except KeyboardInterrupt:
            # Clean exit on Ctrl+C
            pass
        finally:
            self.running = False
            self.cleanup()
