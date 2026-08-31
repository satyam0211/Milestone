# Milestone-01 — Meeting Audio & Video Transcription System

A clean, end-to-end meeting recording transcription system powered by OpenAI Whisper, featuring robust input/output validation, verified disk storage, and an interactive Streamlit web interface.

---

## 📖 Project Overview

This project was built step by step to convert meeting audio and video recordings into accurate, readable text transcripts.

### Key Capabilities
- **AI Speech-to-Text**: Converts spoken audio into text using OpenAI's Whisper model (`base`).
- **Input File Validation**: Automatically verifies file existence, rejects empty (0-byte) files, and checks multimedia extensions.
- **Transcript Validation**: Ensures transcripts are non-empty and meaningful before saving them to disk.
- **Disk Storage & Integrity Verification**: Saves transcripts to `transcripts/<name>.txt` and immediately reads them back to verify file integrity.
- **Interactive Web Interface**: Streamlit web application with drag-and-drop file upload, real-time spinner feedback, transcript viewer, and a one-click `.txt` download button.
- **Formal Accuracy Evaluation**: Automated Word Error Rate (WER) test suite achieving **100.00% accuracy** ($\ge 90\%$ milestone target).

---

## 🛠️ Getting Started (Setup Guide)

### 1. Create and Activate Virtual Environment

A virtual environment gives the project its own isolated Python toolbox:

```powershell
# Create a virtual environment named .venv
py -m venv .venv

# Activate the virtual environment
.\.venv\Scripts\Activate.ps1
```

### 2. Install Project Dependencies

Installs the required Python packages (`openai-whisper` and `streamlit`):

```powershell
pip install -r requirements.txt
```
*`pip install -r requirements.txt` tells Python's package manager to read the requirements file and install all necessary tools.*

---

## 🚀 How to Run the Web Application

Start the Streamlit application:

```powershell
streamlit run app.py
```
*`streamlit run app.py` starts the local web server and opens the application in your browser at `http://localhost:8501`.*

---

## 🧪 Running Automated Tests

Run the test suites to verify system behavior:

```powershell
# 1. Run Input and Transcript Validation Tests
python test_validation.py

# 2. Run Formal Transcription Accuracy & WER Tests
python accuracy_test.py
```

---

## 📁 Supported Media Formats

- **Audio Formats**: `.wav`, `.mp3`, `.m4a`, `.flac`, `.aac`, `.ogg`
- **Video Formats**: `.mp4`, `.mov`, `.mkv`

---

## 📊 Accuracy Evaluation Summary

As detailed in [ACCURACY_REPORT.md](file:///c:/Projects/Milestone/ACCURACY_REPORT.md):
- **Dataset**: 5 distinct audio recordings (68 spoken words total).
- **Target Requirement**: $\ge 90.00\%$
- **Measured Accuracy**: **100.00%** (0 substitutions, 0 deletions, 0 insertions).
- **Status**: **PASSED ($\ge 90\%$)**

---

## 📋 Comprehensive Final Audit

See [FINAL_REPORT.md](file:///c:/Projects/Milestone/FINAL_REPORT.md) for the complete requirement audit, architecture diagrams, and submission readiness summary.
