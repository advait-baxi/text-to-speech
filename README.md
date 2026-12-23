# Chatterbox TTS - Batch Text-to-Speech Generator

A Python script for batch text-to-speech generation using **Chatterbox Multilingual TTS** with support for voice cloning, multiple languages, and configurable generation parameters.

---

## 📋 Table of Contents

- [Features](#features)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Model Setup](#model-setup)
- [Configuration](#configuration)
- [Usage](#usage)
- [Folder Structure](#folder-structure)
- [Voice Cloning](#voice-cloning)
- [Troubleshooting](#troubleshooting)
- [License](#license)

---

## ✨ Features

- **Batch Processing**: Processes all `.txt` files in the `input/` folder
- **Multilingual Support**: Hindi (`hi`) and English (`en`) via Chatterbox Multilingual TTS
- **Voice Cloning**: Use reference audio for voice cloning (5-10 second `.wav` files)
- **Configurable Generation**:
  - Language selection
  - Emotion intensity (exaggeration: 0.25–1.0 practical, 0.0–2.0 range)
  - Pacing control (CFG weight: 0.2–0.9 practical, 0.0–1.0 range)
- **Local Model Loading**: Loads model from local path (no internet required at runtime)
- **Modular Architecture**: Clean, reusable modules (logger, file_utils, dir_utils, models)
- **Console Logging**: Clear progress indicators and colored output

---

## 🔧 Prerequisites

- **Python 3.8+** (tested with 3.14)
- **Windows/Linux/macOS**
- **~8-15 GB disk space** for model and dependencies
- **Internet connection** (for initial package/model download)
- **GPU recommended** (CUDA for faster inference; CPU works but slower)

---

## 📦 Installation

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd text-to-speech
```

### 2. Create Virtual Environment

```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# Linux/macOS
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Python Dependencies

```bash
# Upgrade pip first
pip install --upgrade pip

# Install chatterbox-tts (includes multilingual support)
# ⚠️ This downloads PyTorch and other large packages - may take 5-15 minutes
pip install chatterbox-tts
```

### 4. Verify Installation

```bash
python -c "from chatterbox.mtl_tts import ChatterboxMultilingualTTS; print('Installation OK')"
```

---

## 🤖 Model Setup

The script uses **Chatterbox Multilingual TTS** from Hugging Face. You need to download the model locally.

### Option A: Using Hugging Face CLI (Recommended)

```bash
# Install huggingface_hub if not already installed
pip install huggingface_hub

# Download model to local directory
hf download ResembleAI/chatterbox --local-dir "Q:\Ai Models\huggingface\chatterbox-multilingual"
```

### Option B: Using Python Script

```bash
python -c "
from huggingface_hub import snapshot_download
snapshot_download(
    repo_id='ResembleAI/chatterbox',
    local_dir=r'Q:\Ai Models\huggingface\chatterbox-multilingual',
    local_dir_use_symlinks=False
)
"
```

### Option C: Manual Download

1. Visit: https://huggingface.co/ResembleAI/chatterbox
2. Click **"Files and versions"** tab
3. Download all files to: `Q:\Ai Models\huggingface\chatterbox-multilingual\`

### Model Directory Structure

After download, your model directory should look like:

```
Q:\Ai Models\huggingface\chatterbox-multilingual\
├── config.json
├── pytorch_model.bin (or model.safetensors)
├── tokenizer.json
├── tokenizer_config.json
└── ... (other model files)
```

---

## ⚙️ Configuration

Edit `constants.py` to customize behavior:

```python
# ─────────────────────────────────────────────
# MODEL SETTINGS
# ─────────────────────────────────────────────

# Local model directory path (MUST match download location)
MODEL_DIR = r"Q:\Ai Models\huggingface\chatterbox-multilingual"

# ─────────────────────────────────────────────
# GENERATION SETTINGS
# ─────────────────────────────────────────────

# Language: "hi" for Hindi, "en" for English
LANGUAGE = "hi"

# Voice sample: Optional path to a 5-10 sec .wav file
# Examples: r"C:\voices\male_ref.wav" or r".\reference\my_voice.wav"
# If None, uses the default voice from the model
VOICE_SAMPLE = None

# Exaggeration: Emotion & expressiveness intensity (Range: 0.0 to 2.0 | Practical: 0.25 to 1.0)
# 0.3 = calm/neutral, 0.5 = balanced default, 0.8+ = dramatic/expressive (above 1.2 may distort)
EXAGGERATION = 0.5

# CFG Weight: Speaking pace & adherence to voice rhythm (Range: 0.0 to 1.0 | Practical: 0.2 to 0.9)
# Lower = faster/freer delivery (0.3), 0.5 = default, Higher = slower/steadier narration (0.7–0.85)
CFG_WEIGHT = 0.5

# ─────────────────────────────────────────────
# FOLDER SETTINGS (usually don't need to change)
# ─────────────────────────────────────────────

INPUT_FOLDER = "input"
OUTPUT_FOLDER = "output"
REFERENCE_FOLDER = "reference"
DEFAULT_REFERENCE_AUDIO = "reference.wav"
OUTPUT_AUDIO_FORMAT = "wav"
TEXT_FILE_EXTENSION = ".txt"
```

### Configuration Quick Reference

| Constant | Type | Default | Description |
|----------|------|---------|-------------|
| `MODEL_DIR` | `str` | `Q:\Ai Models\...` | **Required**: Path to local model |
| `LANGUAGE` | `str` | `"hi"` | `"hi"` (Hindi) or `"en"` (English) |
| `VOICE_SAMPLE` | `str/None` | `None` | Path to reference `.wav` for cloning |
| `EXAGGERATION` | `float` | `0.5` | 0.25–1.0 (practical), 0.0–2.0 (range). 0.3=calm, 0.5=balanced, 0.8+=dramatic, >1.2 may distort |
| `CFG_WEIGHT` | `float` | `0.5` | 0.2–0.9 (practical), 0.0–1.0 (range). 0.3=faster/freer, 0.5=default, 0.7–0.85=slower/steadier |

---

## 🎬 Documentary Voice Presets

Pre-tuned settings for different documentary narration styles. Copy these values to your `constants.py`:

| Documentary Style | EXAGGERATION | CFG_WEIGHT | Sound & Pacing |
|-------------------|--------------|------------|----------------|
| **Classic / Historical** *(Recommended starting point)* | 0.45 | 0.75 | Measured, clear, grounded, and serious—lets the story carry the weight rather than melodrama. |
| **Dramatic / Investigative / True Crime** | 0.60 | 0.80 | Slow, deliberate, slightly heavier emphasis on key words and dramatic pauses. |
| **Nature / Educational / Explainer** | 0.55 | 0.70 | Warm, engaging, and easy to follow without feeling sluggish. |

### How to Use Presets

```python
# In constants.py, uncomment and adjust:

# Classic / Historical Documentary
EXAGGERATION = 0.45
CFG_WEIGHT = 0.75

# Dramatic / Investigative / True Crime
# EXAGGERATION = 0.60
# CFG_WEIGHT = 0.80

# Nature / Educational / Explainer
# EXAGGERATION = 0.55
# CFG_WEIGHT = 0.70
```

> **Tip**: Start with **Classic/Historical** (0.45 / 0.75) as it's the most versatile. Adjust ±0.05–0.10 based on your specific content and voice sample.

---

## ▶️ Usage

### Basic Usage

```bash
# Activate virtual environment
.venv\Scripts\activate

# Run the script
python chatter-box-tts.py
```

### What Happens

1. **Validates** `input/` and `output/` folders exist
2. **Loads** model from `MODEL_DIR`
3. **Finds** reference audio (priority: `VOICE_SAMPLE` → `reference/reference.wav` → auto-discover)
4. **Processes** all `.txt` files in `input/` alphabetically
5. **Generates** `.wav` files in `output/` with same base filename
6. **Reports** success/failure summary

### Example Output

```
[Chatterbox TTS] ==================================================
[Chatterbox TTS] Chatterbox TTS - Batch Text-to-Speech Generator
[Chatterbox TTS] ==================================================
[Chatterbox TTS] Output directory ready: D:\Github\text-to-speech\output
[Chatterbox TTS] Reference audio found (by name): my_voice.wav
[Chatterbox TTS] Found 3 text file(s) to process
[Chatterbox TTS] Initializing Chatterbox Multilingual TTS engine...
[Chatterbox TTS]   Model directory: Q:\Ai Models\huggingface\chatterbox-multilingual
[Chatterbox TTS]   Language: hi
[Chatterbox TTS]   Exaggeration: 0.5
[Chatterbox TTS]   CFG Weight: 0.5
[Chatterbox TTS]   Voice sample: reference\my_voice.wav
[Chatterbox TTS] ✓ TTS engine initialized successfully
[Chatterbox TTS] Using voice sample: reference\my_voice.wav
[Chatterbox TTS] --------------------------------------------------
[Chatterbox TTS] Starting batch processing...
[Chatterbox TTS] --------------------------------------------------
[Chatterbox TTS] [1/3] Processing: hello.txt
[Chatterbox TTS]   Generating speech (45 characters)...
[Chatterbox TTS]   Language: hi, Exaggeration: 0.5, CFG Weight: 0.5
[Chatterbox TTS] ✓ Saved: hello.wav
[Chatterbox TTS] [2/3] Processing: story.txt
[Chatterbox TTS]   Generating speech (1230 characters)...
[Chatterbox TTS]   Language: hi, Exaggeration: 0.5, CFG Weight: 0.5
[Chatterbox TTS] ✓ Saved: story.wav
[Chatterbox TTS] [3/3] Processing: poem.txt
[Chatterbox TTS]   Generating speech (567 characters)...
[Chatterbox TTS]   Language: hi, Exaggeration: 0.5, CFG Weight: 0.5
[Chatterbox TTS] ✓ Saved: poem.wav
[Chatterbox TTS] --------------------------------------------------
[Chatterbox TTS] Processing complete!
[Chatterbox TTS]   Successful: 3
[Chatterbox TTS]   Failed:     0
[Chatterbox TTS]   Total:      3
[Chatterbox TTS]   Output folder: D:\Github\text-to-speech\output
[Chatterbox TTS] ==================================================
```

---

## 📊 Understanding the Sampling Progress Bar

When generating audio, you will notice a progress bar like `Sampling: 29% | 293/1000` in the console output. **The progress bar rarely reaches `100%` (e.g., it may stop at `11%`, `29%`, or `31%`). This is normal behavior and does not mean the generation failed or was cut short.**

### Why It Stops Early

| Concept | Details |
|---------|---------|
| **Maximum Token Budget** | Chatterbox allocates a maximum buffer of **1,000 speech tokens** per generation call (~25 tokens per second of audio ≈ 40 seconds max). |
| **Automatic End-of-Speech** | As soon as the model finishes speaking the last word of your input text, its internal `alignment_stream_analyzer` detects the end and triggers an **End-of-Speech (EOS)** signal to stop generation immediately—avoiding trailing silence. |
| **Progress Percentage** | Reflects tokens used vs. maximum budget (1000), not completion status. |

### Example Interpretations

| Progress Display | Tokens Used | Approx. Audio Duration |
|------------------|-------------|------------------------|
| `Sampling: 11% | 110/1000` | 110 | ~4.4 seconds |
| `Sampling: 29% | 293/1000` | 293 | ~11.7 seconds |
| `Sampling: 31% | 310/1000` | 310 | ~12.4 seconds |

> ⚠️ **Important Note on Text Length**: If a single text block is too long (over ~500 characters) and the progress bar hits **`100% (1000/1000)`**, the audio **will be cut off** before the text finishes speaking.
>
> **Best Practice**: Always split long scripts into smaller chunks of **1–3 sentences (under 250–300 characters)** per input file. The script processes each `.txt` file as a separate generation call.

---

## 📁 Folder Structure

```
text-to-speech/
├── .venv/                          # Virtual environment
├── input/                          # 📥 PUT .txt FILES HERE
│   ├── hello.txt
│   ├── story.txt
│   └── poem.txt
├── output/                         # 📤 GENERATED .wav FILES HERE
│   ├── hello.wav
│   ├── story.wav
│   └── poem.wav
├── reference/                      # 🎤 OPTIONAL: VOICE SAMPLES HERE
│   ├── reference.wav               # Default name (auto-detected)
│   ├── male_ref.wav
│   └── female_ref.wav
├── chatter-box-tts.py             # Main script
├── constants.py                   # Configuration
├── logger.py                      # Logging module
├── file_utils.py                  # File utilities
├── dir_utils.py                   # Directory utilities
├── models.py                      # Data models (dataclasses)
├── requirements.txt               # Python dependencies
└── README.md                      # This file
```

---

## 🎤 Voice Cloning

### Supported Formats

- `.wav` (recommended, uncompressed)
- `.mp3`, `.flac`, `.ogg`, `.m4a`, `.aac`

### Requirements for Best Results

- **Duration**: 5–10 seconds
- **Sample Rate**: 16kHz or higher (model resamples internally)
- **Channels**: Mono preferred (stereo will be mixed)
- **Content**: Clear speech, minimal background noise
- **Format**: Single speaker

### How to Use

**Method 1: Drop in `reference/` folder**
```bash
# Place your voice sample as reference/reference.wav
# Script auto-detects this file
```

**Method 2: Set `VOICE_SAMPLE` in `constants.py`**
```python
VOICE_SAMPLE = r"C:\path\to\my_voice.wav"
```

**Method 3: Multiple voices (process separately)**
```bash
# For different voices per file, run script multiple times
# with different VOICE_SAMPLE settings
```

### Voice Sample Priority

1. `VOICE_SAMPLE` constant (explicit path in `constants.py`)
2. `reference/reference.wav` (default name in reference folder)
3. First supported audio file found in `reference/` (alphabetical)
4. **None** → Uses model's default voice

---

## 🛠 Troubleshooting

### Common Issues

#### 1. `ModuleNotFoundError: No module named 'chatterbox'`

**Cause**: Package not installed or wrong environment.

**Solution**:
```bash
# Ensure venv is activated
.venv\Scripts\activate

# Reinstall
pip install chatterbox-tts --force-reinstall --no-cache-dir
```

#### 2. `FileNotFoundError: Model directory not found`

**Cause**: `MODEL_DIR` path incorrect or model not downloaded.

**Solution**:
```python
# Check constants.py - verify path exists
MODEL_DIR = r"Q:\Ai Models\huggingface\chatterbox-multilingual"

# Verify in Python
import os
print(os.path.exists(MODEL_DIR))  # Should print True
```

#### 3. `RuntimeError: CUDA out of memory`

**Cause**: GPU memory insufficient for model.

**Solution**:
- Close other GPU applications
- Use CPU: Set `CUDA_VISIBLE_DEVICES=-1` before running
- Or reduce batch size (not applicable here - processes one at a time)

#### 4. `ImportError: ChatterboxMultilingualTTS not available`

**Cause**: Installed version doesn't have multilingual support.

**Solution**:
```bash
pip install --upgrade chatterbox-tts
# Ensure version >= 0.1.0 with mtl_tts module
```

#### 5. Generated audio is silent / distorted

**Cause**: Text encoding issues or model mismatch.

**Solution**:
- Ensure `.txt` files are UTF-8 encoded
- Try `EXAGGERATION = 0.5`, `CFG_WEIGHT = 0.5` (defaults)
- Check reference audio is valid (play it first)

#### 6. Slow generation on CPU

**Cause**: No GPU acceleration.

**Solution**:
- Install CUDA-enabled PyTorch: `pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121`
- Ensure NVIDIA drivers installed
- Accept slower CPU inference (can be 10-50x slower)

#### 7. Hindi text not rendering correctly

**Cause**: Text file encoding or font issues.

**Solution**:
- Save `.txt` files as **UTF-8** (not ANSI)
- Use Notepad++ → Encoding → UTF-8
- Or VS Code: bottom right → UTF-8

---

### Getting Help

1. **Check logs** - Script outputs detailed progress
2. **Verify paths** - `MODEL_DIR`, `input/`, `reference/`
3. **Test minimal case** - Single short `.txt` file, no voice sample
4. **Check dependencies** - `pip list | grep -E "chatterbox|torch"`

---

## 📄 License

MIT License - See [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- [Chatterbox TTS](https://github.com/resemble-ai/chatterbox) by Resemble AI
- [Hugging Face](https://huggingface.co) for model hosting
- PyTorch team for the ML framework

---

## 📝 Changelog

| Version | Date | Changes |
|---------|------|---------|
| 1.0.0 | 2026-12-23 | Initial release with multilingual support, voice cloning, batch processing |

---

**Happy TTS Generation!** 🎙️