"""
File utilities module for Chatterbox TTS application.

Provides reusable functions for reading text files and generating output filenames.
"""

from pathlib import Path
from typing import Optional

from settings.common import OUTPUT_AUDIO_FORMAT, OUTPUT_DIR


def read_text_file(file_path: Path, encoding: str = 'utf-8') -> Optional[str]:
    """
    Read text content from a file with fallback encoding.

    Args:
        file_path: Path to the text file
        encoding: Primary encoding to try (default: utf-8)

    Returns:
        Text content as string, or None if reading fails
    """
    try:
        with open(file_path, 'r', encoding=encoding) as f:
            content = f.read().strip()

        return content if content else None

    except UnicodeDecodeError:

        # Try with latin-1 as fallback
        try:

            with open(file_path, 'r', encoding='latin-1') as f:
                content = f.read().strip()

            return content if content else None

        except Exception:
            return None

    except Exception:
        return None


def generate_output_filename(input_file: Path, output_dir: Path = OUTPUT_DIR,
                             output_format: str = OUTPUT_AUDIO_FORMAT) -> Path:
    """
    Generate output filename based on input filename.

    Args:
        input_file: Path to input text file
        output_dir: Output directory (default: OUTPUT_DIR from constants)
        output_format: Output audio format extension (default: OUTPUT_AUDIO_FORMAT from constants)

    Returns:
        Path for output audio file
    """
    stem = input_file.stem
    output_filename = f"{stem}.{output_format}"
    return output_dir / output_filename


def ensure_output_dir(output_dir: Path = OUTPUT_DIR) -> bool:
    """
    Ensure output directory exists.

    Args:
        output_dir: Directory to create (default: OUTPUT_DIR from constants)

    Returns:
        True if directory exists or was created, False on error
    """
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        return True
    
    except OSError:
        return False
