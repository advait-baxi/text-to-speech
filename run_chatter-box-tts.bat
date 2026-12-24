@echo off
title Chatterbox TTS - Text-to-Speech Generator
cd /d "%~dp0"

echo Starting Chatterbox TTS

call ".venv\Scripts\activate.bat"
python chatter-box-tts.py

pause
