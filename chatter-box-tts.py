#!/usr/bin/env python
"""
Chatterbox TTS - Batch Text-to-Speech Generator
================================================

This script reads text files from the 'input' folder and generates audio files
in the 'output' folder using the Chatterbox Multilingual TTS library. It supports 
voice cloning using a reference audio file from the 'reference' folder.

Features:
- Processes all .txt files in the input folder
- Uses a single reference audio for voice cloning (if available)
- Supports multiple reference audio formats (WAV, MP3, FLAC, OGG, M4A, AAC)
- Outputs uncompressed WAV files
- Console-only logging with clear progress indicators
- Automatic device detection (CPU/GPU)
- Error handling and validation
- Modular design with reusable utility modules
- Local model loading from specified path
- Configurable language, voice, exaggeration, and pacing
- Interactive user prompts for permission and continuation

Usage:
    python chatter-box-tts.py

Folder Structure:
    project/
    ├── input/           # Place .txt files here
    ├── output/          # Generated .wav files will appear here
    ├── reference/       # Place reference audio file here (optional)
    ├── chatter-box-tts.py
    ├── constants.py
    ├── logger.py
    ├── utils/
    │   ├── dir_utils.py
    │   └── file_utils.py
    ├── models.py
    └── requirements.txt

Requirements:
    - chatterbox-tts (install via: pip install chatterbox-tts)
    - Python 3.8+

Author: Text-to-Speech Project
License: MIT
"""
import sys
import torch
import soundfile
import perth

from pathlib import Path
from typing import Optional, List

# Import Chatterbox Multilingual TTS
from chatterbox.mtl_tts import ChatterboxMultilingualTTS

from utils.dir_utils import validate_directories, get_input_files, get_reference_audio_info
from utils.file_utils import read_text_file, generate_output_filename

from logger import Logger
from models import ProcessingResult

# Common settings (folders, file formats)
from settings.common import (INPUT_DIR,
                             OUTPUT_DIR,
                             TEXT_FILE_EXTENSION,
                             DEFAULT_REFERENCE_AUDIO)

# Chatterbox-specific settings (model, generation params, presets)
from settings.chatterbox import (MODEL_DIR,
                                 LANGUAGE,
                                 VOICE_SAMPLE,
                                 EXAGGERATION,
                                 CFG_WEIGHT,
                                 apply_preset,
                                 DOCUMENTARY_PRESETS,
                                 get_preset,
                                 VALID_RANGES,
                                 PRACTICAL_RANGES)

# Add the project root to Python path for imports
sys.path.insert(0, str(Path(__file__).parent))

if perth.PerthImplicitWatermarker is None:
    perth.PerthImplicitWatermarker = perth.DummyWatermarker


def process_text_files(tts_engine, 
                       reference_audio: Optional[Path],
                       input_files: List[Path],
                       logger: Logger,
                       language: str = LANGUAGE,
                       exaggeration: float = EXAGGERATION,
                       cfg_weight: float = CFG_WEIGHT) -> ProcessingResult:
    """
    Process all text files and generate audio.

    Args:
        tts_engine: Initialized ChatterboxMultilingualTTS instance
        reference_audio: Path to reference audio file, or None
        input_files: List of input text file paths
        logger: Logger instance for output
        language: Language code ("hi" for Hindi, "en" for English)
        exaggeration: Emotion & expressiveness intensity (Range: 0.0-2.0, Practical: 0.25-1.0)
                     0.3=calm, 0.5=balanced, 0.8+=dramatic, >1.2 may distort
        cfg_weight: Speaking pace & adherence to voice rhythm (Range: 0.0-1.0, Practical: 0.2-0.9)
                    0.3=faster/freer, 0.5=default, 0.7-0.85=slower/steadier

    Returns:
        ProcessingResult with success and failure counts
    """
    success_count = 0
    failure_count = 0

    for i, input_file in enumerate(input_files, 1):

        logger.progress(i, len(input_files), input_file.name)

        # Read text content
        text = read_text_file(input_file)
        if text is None:

            logger.error(f"Skipping {input_file.name}: empty or unreadable file")
            failure_count += 1
            continue

        # Generate output path
        output_file = generate_output_filename(input_file)

        try:
            # Generate speech
            logger.detail(f"Generating speech ({len(text)} characters)...")
            logger.detail(f"  Language: {language}, Exaggeration: {exaggeration}, CFG Weight: {cfg_weight}")

            # Prepare generation kwargs
            gen_kwargs = {"language_id": language,
                          "exaggeration": exaggeration,
                          "cfg_weight": cfg_weight}
            
            if reference_audio:
                gen_kwargs["audio_prompt_path"] = str(reference_audio)
            
            audio = tts_engine.generate(text, **gen_kwargs)

            logger.detail(f"Saving the output file: {output_file.name}")

            # Save audio
            soundfile.write(str(output_file), audio.squeeze().cpu().numpy(), tts_engine.sr)

            logger.success(f"Saved: {output_file.name}")
            success_count += 1

        except Exception as e:

            logger.error(f"Failed to generate audio for {input_file.name}: {e}")
            failure_count += 1

    return ProcessingResult(success_count=success_count, failure_count=failure_count)


def ask_permission(input_files: List[Path], logger: Logger) -> bool:
    """
    List input files and ask user for permission to start conversion.
    
    Args:
        input_files: List of input text file paths
        logger: Logger instance for output
        
    Returns:
        True if user grants permission (Y/y), False otherwise (N/n)
    """
    logger.subsection("Files to Convert")
    logger.log(f"Found {len(input_files)} text file(s) in '{INPUT_DIR}':")
    logger.log("")
    
    for i, input_file in enumerate(input_files, 1):

        try:

            text = read_text_file(input_file)
            char_count = len(text) if text else 0

        except Exception:
            char_count = 0

        logger.log(f"  {i:3d}. {input_file.name} ({char_count} characters)")
    
    logger.log("")
    logger.log(f"Total: {len(input_files)} file(s) will be converted to WAV format.")
    logger.log("")
    
    while True:

        try:

            response = input("  Proceed with conversion? (Y/N): ").strip().upper()
            if response == "Y":

                logger.log("")
                logger.log("✓ Permission granted. Starting conversion...")
                logger.log("")

                return True
            
            elif response == "N":

                logger.log("")
                logger.log("✗ Conversion cancelled by user.")
                logger.log("")

                return False
            
            else:
                logger.log("  Invalid input. Please press Y or N.")

        except (EOFError, KeyboardInterrupt):

            logger.log("")
            logger.log("✗ Conversion cancelled by user.")
            logger.log("")

            return False


def ask_continue(logger: Logger) -> bool:
    """
    Ask user whether to continue with another batch or quit.
    
    Args:
        logger: Logger instance for output
        
    Returns:
        True if user wants to continue (c), False if quit (q)
    """
    logger.log("")

    while True:

        try:

            response = input("  Press 'c' to continue with more files or 'q' to quit: ").strip().lower()
            if response == "c":

                logger.log("")
                logger.log("→ Restarting conversion process...")
                logger.log("")

                return True
            
            elif response == "q":

                logger.log("")
                logger.log("✓ Exiting Chatterbox TTS.")
                logger.log("")

                return False
            
            else:
                logger.log("  Invalid input. Please press 'c' to continue or 'q' to quit.")

        except (EOFError, KeyboardInterrupt):

            logger.log("")
            logger.log("✓ Exiting Chatterbox TTS.")
            logger.log("")

            return False


def main() -> int:
    """
    Main entry point for the TTS script.
    Supports continuous loop: list files -> ask permission -> convert -> ask continue/quit.
    
    Returns:
        Exit code (0 for success, 1 for failure)
    """
    # Initialize logger
    logger = Logger()

    # Validate directories once at startup
    validation_result = validate_directories()
    if not validation_result.success:

        logger.error(validation_result.error_message)
        logger.log(f"Please create the folder and add .txt files: {INPUT_DIR}")

        return 1

    logger.log(f"Output directory ready: {OUTPUT_DIR}")

    # Find reference audio once at startup
    ref_info = get_reference_audio_info(reference_filename=DEFAULT_REFERENCE_AUDIO)
    reference_audio = ref_info.path
    
    if reference_audio:

        if ref_info.found_by_name:
            logger.success(f"Reference audio found (by name): {reference_audio.name}")
        else:
            logger.success(f"Reference audio found (auto-discovered): {reference_audio.name}")
    else:

        logger.log("Reference directory not found or no audio file present.")
        logger.log("Voice cloning will be disabled. Using default voice.")

    # Initialize Chatterbox Multilingual TTS once at startup
    try:

        logger.section("Initializing Chatterbox Multilingual TTS Engine")
        logger.log(f"  Model directory: {MODEL_DIR}")
        logger.log(f"  Language: {LANGUAGE}")
        logger.log(f"  Exaggeration: {EXAGGERATION}")
        logger.log(f"  CFG Weight: {CFG_WEIGHT}")

        if VOICE_SAMPLE:
            logger.log(f"  Voice sample: {VOICE_SAMPLE}")

        device = "cuda" if torch.cuda.is_available() else "cpu"

        # Load model from local path
        tts = ChatterboxMultilingualTTS.from_local(ckpt_dir=MODEL_DIR, device=device)
        
        logger.success("TTS engine initialized successfully")

    except ImportError as e:

        logger.error(f"Import error: {e}")
        logger.log("Run: .venv\\Scripts\\pip install chatterbox-tts")
        return 1
    
    except Exception as e:

        logger.error(f"Failed to initialize TTS engine: {e}")
        logger.log(f"Ensure model exists at: {MODEL_DIR}")
        return 1

    # Determine voice sample to use
    # Priority: VOICE_SAMPLE constant > reference_audio from folder > None
    voice_sample_path = VOICE_SAMPLE
    if voice_sample_path is None:
        voice_sample_path = reference_audio
    
    if voice_sample_path:
        logger.log(f"Using voice sample: {voice_sample_path}")
    else:
        logger.log("No voice sample specified. Using default model voice.")

    # Main loop: list files -> ask permission -> convert -> ask continue/quit
    while True:

        logger.section("Chatterbox TTS - Batch Conversion")

        # Get input files for this cycle
        input_files = get_input_files()
        
        if not input_files:

            logger.warning(f"No {TEXT_FILE_EXTENSION} files found in input folder: {INPUT_DIR}")
            logger.log("Add text files to the input folder to continue.")
            
            if not ask_continue(logger):
                return 0
            
            continue

        # List files and ask for permission
        if not ask_permission(input_files, logger):

            logger.log("Conversion cancelled. Returning to file selection...")
            logger.log("")
            
            if not ask_continue(logger):
                return 0
            
            continue

        # Process all files
        logger.subsection("Starting batch processing...")

        result = process_text_files(tts,
                                    voice_sample_path,
                                    input_files,
                                    logger,
                                    language=LANGUAGE,
                                    exaggeration=EXAGGERATION,
                                    cfg_weight=CFG_WEIGHT)

        # Summary
        logger.subsection("Processing complete!")

        logger.log(f"  Successful: {result.success_count}")
        logger.log(f"  Failed:     {result.failure_count}")
        logger.log(f"  Total:      {result.total}")
        logger.log(f"  Output folder: {OUTPUT_DIR}")
        
        logger.section("")

        # Ask user to continue or quit
        if not ask_continue(logger):
            return 0

        # Loop continues back to listing input files


if __name__ == "__main__":
    sys.exit(main())