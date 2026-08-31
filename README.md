# Milestone-01

Audio Processing & Transcription Project

## Project Goal

This project is being developed to process meeting recordings and generate text transcripts.

## Planned Features

- Whisper transcription
- File upload validation
- Transcript validation
- Streamlit interface
- Transcription accuracy testing

## Current Setup

The project uses Python.

A separate Python virtual environment (`.venv`) is used for the project so that its Python packages remain isolated from other projects.

## Current Progress

The project currently supports the following capabilities:

- **Input File Validation**: Inspects input files before processing (checks existence, rejects empty files, and validates multimedia extensions).
- **Whisper Speech-to-Text Transcription**: Uses the Whisper `base` model to transcribe speech from audio and video recordings.
- **Transcript Output Validation**: Validates that generated transcripts are non-null, non-empty, and contain meaningful text (rejecting empty or whitespace-only results).
- **Transcript Storage & Verification**:
  - Automatically derives safe output file paths (e.g., `transcripts/meeting.txt`).
  - Saves transcripts to plain text files.
  - Reads back and verifies that the saved file exists, is non-empty, and matches the generated text.

### Supported Input Formats

- **Audio**: `.wav`, `.mp3`, `.m4a`, `.flac`, `.aac`, `.ogg`
- **Video**: `.mp4`, `.mov`, `.mkv`

## Not Implemented Yet

- Streamlit web interface
- Formal transcription accuracy testing and WER calculation
