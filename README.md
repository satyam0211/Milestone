# Milestone-01

Audio Processing & Transcription Project

## Project Goal

This project is being developed to process meeting recordings and generate verified text transcripts.

## Planned Features

- Whisper transcription
- File upload validation
- Transcript validation
- Streamlit interface
- Transcription accuracy testing

## How to Run the Application

To launch the Streamlit web application on your computer:

```powershell
# Activate the virtual environment (if not already active)
.\.venv\Scripts\Activate.ps1

# Start the Streamlit web interface
streamlit run app.py
```

Then open your browser at `http://localhost:8501`.

## Current Progress

The project currently supports the following capabilities:

- **Streamlit Web Interface (`app.py`)**:
  - File upload widget supporting audio and video files.
  - Interactive "Transcribe" button.
  - Real-time processing feedback / spinner during transcription.
  - Transcript output display area with a one-click `.txt` download button.
- **Input File Validation (`validator.py`)**:
  - Verifies file existence and rejects empty (0-byte) files.
  - Checks file extensions against supported multimedia formats.
  - Rejects unsupported files with clear error messages.
- **Whisper Speech-to-Text Transcription (`transcribe.py`)**:
  - Uses OpenAI Whisper (`base` model) to transcribe audio and video files.
- **Transcript Validation & Verification**:
  - Validates that transcripts are non-null, non-empty, and contain meaningful text.
  - Safely saves transcripts to disk (`transcripts/<filename>.txt`).
  - Reads back saved transcript files to verify on-disk integrity.

### Supported Input Formats

- **Audio**: `.wav`, `.mp3`, `.m4a`, `.flac`, `.aac`, `.ogg`
- **Video**: `.mp4`, `.mov`, `.mkv`

## Not Implemented Yet

- Formal transcription accuracy testing (measuring Word Error Rate and meeting the 90%+ accuracy milestone requirement).
