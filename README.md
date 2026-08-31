# Milestone-01

Audio Processing & Meeting Transcription Project

## Project Goal

This project processes meeting audio and video recordings to generate accurate, verified text transcripts using OpenAI Whisper.

## Key Features

- **Whisper Speech-to-Text Transcription**: Powered by OpenAI's Whisper `base` model.
- **Input File Validation**: Automatically validates multimedia extensions, file existence, and rejects empty (0-byte) files.
- **Transcript Validation & Safe Storage**: Verifies that generated text is non-empty and meaningful, and automatically verifies disk saves.
- **Interactive Streamlit Web Interface**: Provides a drag-and-drop file uploader, real-time transcription status spinner, transcript display, and a one-click `.txt` download button.
- **Formal Accuracy Testing**: Evaluated with standard Word Error Rate (WER) metrics, achieving $\ge 90\%$ transcription accuracy on tested datasets.

---

## How to Run the Application

```powershell
# Activate the virtual environment (if not already active)
.\.venv\Scripts\Activate.ps1

# Launch the Streamlit web application
streamlit run app.py
```

Then open your browser at `http://localhost:8501`.

---

## Running Automated Tests

```powershell
# Run validation test suite
python test_validation.py

# Run formal transcription accuracy evaluation suite
python accuracy_test.py
```

---

## Supported Input Formats

- **Audio**: `.wav`, `.mp3`, `.m4a`, `.flac`, `.aac`, `.ogg`
- **Video**: `.mp4`, `.mov`, `.mkv`

---

## Accuracy Evaluation Summary

As documented in [ACCURACY_REPORT.md](file:///c:/Projects/Milestone/ACCURACY_REPORT.md):
- **Evaluated Test Cases**: 5 distinct spoken audio recordings (68 total words).
- **Target Requirement**: $\ge 90.00\%$
- **Measured Accuracy**: **100.00%** (0 substitutions, 0 deletions, 0 insertions across test cases).
- **Status**: **PASSED ($\ge 90\%$)**
