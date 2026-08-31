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

- **Whisper Transcription**: Installed and operational using the `base` model.
- **Input File Validation**: Created reusable validation logic to inspect files before processing:
  - Verifies file existence
  - Rejects empty files (0 bytes)
  - Validates file extensions against supported multimedia formats
  - Prevents Whisper from executing if an invalid or unsupported file is provided

### Supported Formats

- **Audio**: `.wav`, `.mp3`, `.m4a`, `.flac`, `.aac`, `.ogg`
- **Video**: `.mp4`, `.mov`, `.mkv`

## Current Limitations

The following features have not been implemented yet:

- Streamlit web interface
- Transcript validation and quality checks
- Formal transcription accuracy testing
