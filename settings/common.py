"""
Common/Shared settings for Chatterbox TTS application.

These settings are reusable across different TTS engines and applications.
"""

from pathlib import Path
from typing import Set

# ─────────────────────────────────────────────
# BASE DIRECTORY
# ─────────────────────────────────────────────

# Base directory of the project
BASE_DIR = Path(__file__).parent.parent.resolve()

# ─────────────────────────────────────────────
# FOLDER SETTINGS
# ─────────────────────────────────────────────

# Folder names (relative to BASE_DIR)
INPUT_FOLDER = "input"
OUTPUT_FOLDER = "output"
REFERENCE_FOLDER = "reference"

# Full paths (Path objects)
INPUT_DIR = BASE_DIR / INPUT_FOLDER
OUTPUT_DIR = BASE_DIR / OUTPUT_FOLDER
REFERENCE_DIR = BASE_DIR / REFERENCE_FOLDER

# ─────────────────────────────────────────────
# FILE FORMAT SETTINGS
# ─────────────────────────────────────────────

# Supported audio formats for reference audio (lowercase with dot)
SUPPORTED_AUDIO_EXTENSIONS: Set[str] = {".wav", ".mp3"}

# Output audio format (extension without dot)
OUTPUT_AUDIO_FORMAT = "wav"

# Text file extension (with dot)
TEXT_FILE_EXTENSION = ".txt"

# Default reference audio filename (used when auto-discovering)
DEFAULT_REFERENCE_AUDIO = "reference.wav"

# ─────────────────────────────────────────────
# LOGGING SETTINGS
# ────────────────────────────────────────────-

# Prefix for all log messages
LOG_PREFIX = "[Chatterbox TTS]"