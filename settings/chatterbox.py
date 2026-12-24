"""
Chatterbox TTS specific settings.

These settings are specific to the Chatterbox Multilingual TTS engine.
"""

from pathlib import Path
from typing import Dict
from dataclasses import dataclass

# ─────────────────────────────────────────────
# MODEL SETTINGS
# ─────────────────────────────────────────────

# Local model directory path (MUST match download location)
# Download from: https://huggingface.co/ResembleAI/chatterbox
MODEL_DIR = Path(r"Q:\Ai Models\huggingface\chatterbox-multilingual")

# ─────────────────────────────────────────────
# GENERATION PARAMETERS
# ─────────────────────────────────────────────

# Language: "hi" for Hindi, "en" for English
LANGUAGE = "hi"

# Voice sample: Optional path to a 5-10 sec .wav file for voice cloning
# Examples: Path(r"C:\voices\male_ref.wav") or Path(r".\reference\my_voice.wav")
# If None, uses the default voice from the model
VOICE_SAMPLE = Path(r".\reference\hi-male-1.wav")

# Exaggeration: Emotion & expressiveness intensity
# Range: 0.0 to 2.0 | Practical: 0.25 to 1.0
# 0.3 = calm/neutral, 0.5 = balanced default, 0.8+ = dramatic/expressive (above 1.2 may distort)
EXAGGERATION = 0.3

# CFG Weight: Speaking pace & adherence to voice rhythm
# Range: 0.0 to 1.0 | Practical: 0.2 to 0.9
# Lower = faster/freer delivery (0.3), 0.5 = default, Higher = slower/steadier narration (0.7-0.85)
CFG_WEIGHT = 0.7

# ─────────────────────────────────────────────
# DOCUMENTARY VOICE PRESETS
# ─────────────────────────────────────────────


@dataclass(frozen=True)
class DocumentaryPreset:
    """Pre-tuned settings for documentary narration styles."""
    name: str
    exaggeration: float
    cfg_weight: float
    description: str


DOCUMENTARY_PRESETS: Dict[str, DocumentaryPreset] = {
    "classic": DocumentaryPreset(
        name="Classic / Historical",
        exaggeration=0.45,
        cfg_weight=0.75,
        description="Measured, clear, grounded, and serious—lets the story carry the weight rather than melodrama."
    ),
    "dramatic": DocumentaryPreset(
        name="Dramatic / Investigative / True Crime",
        exaggeration=0.60,
        cfg_weight=0.80,
        description="Slow, deliberate, slightly heavier emphasis on key words and dramatic pauses."
    ),
    "nature": DocumentaryPreset(
        name="Nature / Educational / Explainer",
        exaggeration=0.55,
        cfg_weight=0.70,
        description="Warm, engaging, and easy to follow without feeling sluggish."
    ),
}

# Default preset to use
DEFAULT_PRESET = "classic"


def get_preset(name: str) -> DocumentaryPreset:
    """Get a documentary preset by name (case-insensitive)."""

    key = name.lower().strip()

    if key not in DOCUMENTARY_PRESETS:

        available = ", ".join(DOCUMENTARY_PRESETS.keys())
        raise ValueError(f"Unknown preset: {name}. Available: {available}")
    
    return DOCUMENTARY_PRESETS[key]


def apply_preset(preset_name: str = DEFAULT_PRESET) -> Dict[str, float]:
    """
    Apply a documentary preset and return generation parameters.

    Args:
        preset_name: Name of preset ("classic", "dramatic", "nature")

    Returns:
        Dict with 'exaggeration' and 'cfg_weight' keys
    """
    preset = get_preset(preset_name)
    
    return {
        "exaggeration": preset.exaggeration,
        "cfg_weight": preset.cfg_weight,
    }


# ─────────────────────────────────────────────
# VALIDATION RANGES (for reference)
# ─────────────────────────────────────────────

# Valid ranges for generation parameters
VALID_RANGES = {
    "exaggeration": (0.0, 2.0),
    "cfg_weight": (0.0, 1.0),
    "language": ("hi", "en"),
}

# Practical/recommended ranges (avoid edge cases)
PRACTICAL_RANGES = {
    "exaggeration": (0.25, 1.0),
    "cfg_weight": (0.2, 0.9),
}
