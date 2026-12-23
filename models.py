"""
Data models for Chatterbox TTS application.

Provides dataclasses for structured return values instead of dictionaries/tuples.
"""

from dataclasses import dataclass
from pathlib import Path
from typing import Optional


@dataclass
class DirectoryValidationResult:
    """Result of directory validation."""
    
    success: bool
    error_message: Optional[str] = None
    
    def __bool__(self) -> bool:
        """Allow using as boolean (True if success)."""
        return self.success


@dataclass
class ReferenceAudioInfo:
    """Information about reference audio availability."""

    available: bool
    path: Optional[Path] = None
    directory_exists: bool = False
    is_directory: bool = False
    requested_filename: str = ""
    found_by_name: bool = False
    
    def __bool__(self) -> bool:
        """Allow using as boolean (True if audio available)."""
        return self.available


@dataclass
class ProcessingResult:
    """Result of batch text file processing."""
    
    success_count: int
    failure_count: int
    
    @property
    def total(self) -> int:
        """Total files processed."""
        return self.success_count + self.failure_count
    
    @property
    def all_success(self) -> bool:
        """True if no failures."""
        return self.failure_count == 0
    
    def __bool__(self) -> bool:
        """Allow using as boolean (True if all successful)."""
        return self.all_success