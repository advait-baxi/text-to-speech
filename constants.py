"""
Constants for Chatterbox TTS application.

This module provides backward compatibility by re-exporting from the new settings package.
New code should import directly from `settings` submodules:

    # Common settings (folders, logging, file formats)
    from settings.common import INPUT_DIR, OUTPUT_DIR, LOG_PREFIX
    
    # Chatterbox-specific settings (model, generation params, presets)
    from settings.chatterbox import MODEL_DIR, LANGUAGE, EXAGGERATION, CFG_WEIGHT
    from settings.chatterbox import apply_preset, DOCUMENTARY_PRESETS, get_preset
    from settings.chatterbox import VALID_RANGES, PRACTICAL_RANGES
"""

# Re-export all from settings submodules for backward compatibility
from settings.common import (
    # Common settings
    BASE_DIR,
    INPUT_DIR,
    OUTPUT_DIR,
    REFERENCE_DIR,
    INPUT_FOLDER,
    OUTPUT_FOLDER,
    REFERENCE_FOLDER,
    SUPPORTED_AUDIO_EXTENSIONS,
    OUTPUT_AUDIO_FORMAT,
    TEXT_FILE_EXTENSION,
    DEFAULT_REFERENCE_AUDIO,
    LOG_PREFIX,
)

from settings.chatterbox import (
    # Chatterbox settings
    MODEL_DIR,
    LANGUAGE,
    VOICE_SAMPLE,
    EXAGGERATION,
    CFG_WEIGHT,
    
    # Presets
    DOCUMENTARY_PRESETS,
    apply_preset,
)

# Ensure all expected constants are available
__all__ = [
    "BASE_DIR",
    "INPUT_DIR",
    "OUTPUT_DIR",
    "REFERENCE_DIR",
    "INPUT_FOLDER",
    "OUTPUT_FOLDER",
    "REFERENCE_FOLDER",
    "SUPPORTED_AUDIO_EXTENSIONS",
    "OUTPUT_AUDIO_FORMAT",
    "TEXT_FILE_EXTENSION",
    "DEFAULT_REFERENCE_AUDIO",
    "MODEL_DIR",
    "LANGUAGE",
    "VOICE_SAMPLE",
    "EXAGGERATION",
    "CFG_WEIGHT",
    "LOG_PREFIX",
    "DOCUMENTARY_PRESETS",
    "apply_preset",
]