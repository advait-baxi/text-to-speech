"""
Directory utilities module for Chatterbox TTS application.

Provides reusable functions for directory validation, finding reference audio,
and getting input files.
"""

from pathlib import Path
from typing import List, Optional

from settings.common import (INPUT_DIR,
                             OUTPUT_DIR,
                             REFERENCE_DIR,
                             SUPPORTED_AUDIO_EXTENSIONS,
                             TEXT_FILE_EXTENSION,
                             DEFAULT_REFERENCE_AUDIO)

from models import DirectoryValidationResult, ReferenceAudioInfo


def validate_directories(input_dir: Path = INPUT_DIR,
                         output_dir: Path = OUTPUT_DIR) -> DirectoryValidationResult:
    """
    Validate that required directories exist, create output directory if needed.

    Args:
        input_dir: Input directory path (default: INPUT_DIR from constants)
        output_dir: Output directory path (default: OUTPUT_DIR from constants)

    Returns:
        DirectoryValidationResult with success status and optional error message
    """
    # Check input directory
    if not input_dir.exists():
        return DirectoryValidationResult(success=False, 
                                         error_message=f"Input directory not found: {input_dir}")

    if not input_dir.is_dir():
        return DirectoryValidationResult(success=False, 
                                         error_message=f"Input path is not a directory: {input_dir}")

    # Create output directory if it doesn't exist
    try:
        output_dir.mkdir(parents=True, exist_ok=True)

    except OSError as e:

        return DirectoryValidationResult(success=False, 
                                         error_message=f"Failed to create output directory: {e}")

    return DirectoryValidationResult(success=True)


def find_reference_audio(reference_dir: Path = REFERENCE_DIR) -> Optional[Path]:
    """
    Find a reference audio file in the reference directory.

    Looks for any supported audio format. Returns the first one found
    (sorted alphabetically for consistency).

    Args:
        reference_dir: Reference directory path (default: REFERENCE_DIR from constants)

    Returns:
        Path to reference audio file, or None if not found
    """
    if not reference_dir.exists():
        return None

    if not reference_dir.is_dir():
        return None

    # Find all supported audio files
    audio_files: List[Path] = []

    for ext in SUPPORTED_AUDIO_EXTENSIONS:
        audio_files.extend(reference_dir.glob(f"*{ext}"))
        audio_files.extend(reference_dir.glob(f"*{ext.upper()}"))

    if not audio_files:
        return None

    # Sort for consistent selection
    audio_files.sort()
    return audio_files[0]


def get_input_files(input_dir: Path = INPUT_DIR,
                    extension: str = TEXT_FILE_EXTENSION) -> List[Path]:
    """
    Get all text files from the input directory.

    Args:
        input_dir: Input directory path (default: INPUT_DIR from constants)
        extension: File extension to filter (default: TEXT_FILE_EXTENSION from constants)

    Returns:
        List of Path objects for matching files, sorted alphabetically
    """
    if not input_dir.exists() or not input_dir.is_dir():
        return []

    files = list(input_dir.glob(f"*{extension}"))
    files.sort()

    return files


def get_reference_audio_info(reference_dir: Path = REFERENCE_DIR,
                              reference_filename: str = DEFAULT_REFERENCE_AUDIO) -> ReferenceAudioInfo:
    """
    Get information about reference audio availability.

    First checks for a specific reference audio file (reference_filename).
    If not found, falls back to auto-discovery of any supported audio file.

    Args:
        reference_dir: Reference directory path (default: REFERENCE_DIR from constants)
        reference_filename: Specific reference audio filename to look for
                           (default: DEFAULT_REFERENCE_AUDIO from constants)

    Returns:
        ReferenceAudioInfo dataclass with availability details
    """
    info = ReferenceAudioInfo(available=False,
                            path=None,
                            directory_exists=reference_dir.exists(),
                            is_directory=reference_dir.is_dir() if reference_dir.exists() else False,
                            requested_filename=reference_filename,
                            found_by_name=False)

    if not (info.directory_exists and info.is_directory):
        return info

    # First, try to find the specific requested file
    requested_path = reference_dir / reference_filename
    if requested_path.exists() and requested_path.is_file():

        # Verify it's a supported audio format
        if requested_path.suffix.lower() in SUPPORTED_AUDIO_EXTENSIONS:

            info.available = True
            info.path = requested_path
            info.found_by_name = True

            return info

    # Fall back to auto-discovery
    audio_path = find_reference_audio(reference_dir)
    if audio_path:
        
        info.available = True
        info.path = audio_path
        info.found_by_name = False

    return info