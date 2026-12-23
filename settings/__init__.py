"""
Settings package for Chatterbox TTS application.

Provides organized configuration split into:
- common: Shared/application-wide settings (folders, logging, file formats)
- chatterbox: Chatterbox TTS specific settings (model, generation params)

Usage:
    # Common settings (folders, logging, file formats)
    from settings.common import INPUT_DIR, OUTPUT_DIR, LOG_PREFIX
    
    # Chatterbox-specific settings (model, generation params, presets)
    from settings.chatterbox import MODEL_DIR, LANGUAGE, EXAGGERATION, CFG_WEIGHT
    from settings.chatterbox import apply_preset, DOCUMENTARY_PRESETS, get_preset
    from settings.chatterbox import VALID_RANGES, PRACTICAL_RANGES
"""

# This package intentionally does not import submodules at top level.
# Import directly from settings.common or settings.chatterbox for clarity.