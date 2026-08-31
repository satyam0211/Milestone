"""
Whisper Transcription Pipeline with Input & Transcript Validation
----------------------------------------------------------------
This script runs the complete transcription flow:
1. Input File Validation
2. Whisper Speech-to-Text Transcription
3. Transcript Validation (checks for non-empty, meaningful text)
4. Safe Transcript Saving to disk (transcripts/<name>.txt)
5. Read-back Verification of the saved transcript
"""

import os
import whisper
from validator import (
    validate_file,
    validate_transcript,
    get_safe_transcript_path,
    save_transcript,
    verify_saved_transcript,
)


def transcribe_file(file_path: str, model_name: str = "base", save_output: bool = True) -> str | None:
    """
    Validates, transcribes, checks, and saves a transcript for an audio/video file.

    Args:
        file_path: Path to the input audio or video file.
        model_name: Whisper model size (default: 'base').
        save_output: Whether to automatically save the transcript to transcripts/

    Returns:
        The validated transcript string if successful, or None if any step fails.
    """
    print("=" * 65)
    print("STARTING TRANSCRIPTION PIPELINE")
    print(f"Target File : {file_path}")
    print("=" * 65)

    # Step 1: Input Validation
    print("\n[Step 1: Input Validation] Checking input file...")
    is_file_valid, file_msg = validate_file(file_path)
    if not is_file_valid:
        print(f"[Validation Failed] {file_msg}")
        print("Whisper transcription was skipped.")
        return None
    print(f"[Validation Passed] {file_msg}")

    # Step 2: Load Whisper Model
    print(f"\n[Step 2: Model Loading] Loading Whisper model ('{model_name}')...")
    model = whisper.load_model(model_name)
    print("Model loaded successfully.")

    # Step 3: Transcribe
    print("\n[Step 3: Transcription] Processing speech to text...")
    try:
        result = model.transcribe(file_path, fp16=False)
        raw_text = result.get("text", "")
    except Exception as e:
        print(f"[Transcription Failed] An error occurred during transcription: {str(e)}")
        return None

    # Step 4: Transcript Validation
    print("\n[Step 4: Transcript Validation] Validating generated text...")
    is_transcript_valid, transcript_msg = validate_transcript(raw_text)
    if not is_transcript_valid:
        print(f"[Transcript Invalid] {transcript_msg}")
        return None

    transcript_text = raw_text.strip()
    print(f"[Transcript Valid] {transcript_msg}")
    print("\n" + "-" * 65)
    print("Generated Transcript:")
    print("-" * 65)
    print(transcript_text)
    print("-" * 65)

    # Step 5: Save Transcript to Disk
    if save_output:
        output_path = get_safe_transcript_path(file_path)
        print(f"\n[Step 5: Saving] Saving transcript to '{output_path}'...")
        is_saved, save_msg = save_transcript(transcript_text, output_path)
        if not is_saved:
            print(f"[Save Failed] {save_msg}")
            return None
        print(f"[Saved] {save_msg}")

        # Step 6: Verify Saved Transcript
        print("\n[Step 6: Output Verification] Verifying saved file on disk...")
        is_verified, verify_msg = verify_saved_transcript(output_path, transcript_text)
        if not is_verified:
            print(f"[Verification Failed] {verify_msg}")
            return None
        print(f"[Verified] {verify_msg}")

    return transcript_text


def main():
    # Example execution on sample audio
    sample_file = os.path.join("sample_audio", "test_recording_1.wav")
    transcribe_file(sample_file)


if __name__ == "__main__":
    main()
