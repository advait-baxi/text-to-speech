"""
Logger module for Chatterbox TTS application.

Provides a reusable logger with consistent formatting for console output.
"""

import sys
from typing import Optional

# Import constants for log prefix
from settings.common import LOG_PREFIX


class Logger:
    """A simple logger with formatted console output."""
    
    def __init__(self, prefix: str = LOG_PREFIX, output_stream=None, error_stream=None):
        """
        Initialize the logger.
        
        Args:
            prefix: Prefix for all log messages
            output_stream: Stream for regular output (default: sys.stdout)
            error_stream: Stream for error output (default: sys.stderr)
        """
        self.prefix = prefix
        self.output_stream = output_stream or sys.stdout
        self.error_stream = error_stream or sys.stderr
    
    def _format(self, message: str) -> str:
        """Format message with prefix."""
        return f"{self.prefix} {message}"
    
    def log(self, message: str) -> None:
        """Print a formatted log message to console."""
        print(self._format(message), file=self.output_stream)
    
    def error(self, message: str) -> None:
        """Print a formatted error message to console."""
        print(self._format(f"ERROR: {message}"), file=self.error_stream)
    
    def success(self, message: str) -> None:
        """Print a formatted success message to console."""
        print(self._format(f"✓ {message}"), file=self.output_stream)
    
    def warning(self, message: str) -> None:
        """Print a formatted warning message to console."""
        print(self._format(f"⚠ {message}"), file=self.output_stream)
    
    def info(self, message: str) -> None:
        """Alias for log()."""
        self.log(message)
    
    def section(self, title: str, width: int = 50) -> None:
        """Print a section header."""
        self.log("=" * width)
        self.log(title)
        self.log("=" * width)
    
    def subsection(self, title: str, width: int = 50) -> None:
        """Print a subsection header."""
        self.log("-" * width)
        self.log(title)
        self.log("-" * width)
    
    def progress(self, current: int, total: int, item_name: str) -> None:
        """Print progress indicator."""
        self.log(f"[{current}/{total}] Processing: {item_name}")
    
    def detail(self, message: str, indent: int = 2) -> None:
        """Print a detail line with indentation."""
        self.log(f"{' ' * indent}{message}")


# Default logger instance for convenience
default_logger = Logger()


# Convenience functions for backward compatibility
def print_log(message: str) -> None:
    """Print a formatted log message to console."""
    default_logger.log(message)


def print_error(message: str) -> None:
    """Print a formatted error message to console."""
    default_logger.error(message)


def print_success(message: str) -> None:
    """Print a formatted success message to console."""
    default_logger.success(message)


def print_warning(message: str) -> None:
    """Print a formatted warning message to console."""
    default_logger.warning(message)