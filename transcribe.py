"""
Whisper Transcription Script with Input Validation
--------------------------------------------------
This script validates an input file first, and only invokes Whisper
if the file passes all validation checks.
"""

import os
import whisper
from validator import validate_file

def transcribe_file(file_path: str, model_name: str = "base") -> str | None:
    """
    Validates and transcribes an audio or video file using Whisper.

    Args:
        file_path: Path to the audio or video file.
        model_name: Whisper model size to use (default: 'base').

    Returns:
        The transcript string if successful, or None if validation fails.
    """
    print("=" * 60)
    print("Starting Transcription Pipeline")
    print(f"Target File : {file_path}")
    print("=" * 60)

    # Step 1: Validate the input file
    print("\n[Stage 1: Validation] Checking input file...")
    is_valid, message = validate_file(file_path)

    if not is_valid:
        print(f"[Validation Failed] {message}")
        print("Whisper transcription was skipped because the file is invalid.")
        return None

    print(f"[Validation Passed] {message}")

    # Step 2: Load the Whisper model
    print(f"\n[Stage 2: Model Loading] Loading Whisper model ('{model_name}')...")
    model = whisper.load_model(model_name)
    print("Model loaded successfully.")

    # Step 3: Transcribe
    print("\n[Stage 3: Transcription] Processing speech to text...")
    result = model.transcribe(file_path, fp16=False)

    transcript_text = result["text"].strip()
    print("\n" + "=" * 60)
    print("Transcription Result:")
    print("=" * 60)
    print(transcript_text)
    print("=" * 60)

    return transcript_text

def main():
    # Example test run
    test_audio = os.path.join("sample_audio", "test_recording_1.wav")
    transcript = transcribe_file(test_audio)

    if transcript:
        output_path = "transcript.txt"
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(transcript + "\n")
        print(f"\nTranscript saved to: {output_path}")

if __name__ == "__main__":
    main()
