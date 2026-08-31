"""
Validation Module
-----------------
This module provides reusable validation functions for:
1. Input files (audio and video format, existence, non-empty)
2. Output transcripts (non-empty, meaningful text)
3. Safe transcript file saving and read-back verification
"""

import os

# Central list of supported audio and video formats
SUPPORTED_AUDIO_FORMATS = {".wav", ".mp3", ".m4a", ".flac", ".aac", ".ogg"}
SUPPORTED_VIDEO_FORMATS = {".mp4", ".mov", ".mkv"}
SUPPORTED_FORMATS = SUPPORTED_AUDIO_FORMATS | SUPPORTED_VIDEO_FORMATS


def validate_file(file_path: str) -> tuple[bool, str]:
    """
    Validates whether an input file is acceptable for transcription.

    Checks:
      1. File existence
      2. That the path is a file (not a folder)
      3. That the file is not empty (size > 0 bytes)
      4. That the file extension matches a supported format

    Returns:
      (True, "File is valid.") if the file passes all checks.
      (False, "<Error description>") if validation fails.
    """
    if not file_path:
        return False, "Error: No file path provided."

    # Check 1: File existence
    if not os.path.exists(file_path):
        return False, f"Error: File '{file_path}' does not exist."

    # Check 2: Must be a regular file
    if not os.path.isfile(file_path):
        return False, f"Error: Path '{file_path}' is a directory, not a file."

    # Check 3: File must not be empty
    file_size = os.path.getsize(file_path)
    if file_size == 0:
        return False, f"Error: File '{file_path}' is empty (0 bytes)."

    # Check 4: Supported file format / extension
    _, extension = os.path.splitext(file_path)
    normalized_ext = extension.lower()

    if normalized_ext not in SUPPORTED_FORMATS:
        supported_list = ", ".join(sorted(SUPPORTED_FORMATS))
        return False, f"Error: Unsupported file format '{extension}'. Supported formats: {supported_list}"

    return True, "File is valid."


def validate_transcript(transcript: str | None) -> tuple[bool, str]:
    """
    Validates that a generated transcript exists and contains meaningful text.

    Checks:
      1. Transcript is not None
      2. Transcript is not an empty string
      3. Transcript is not whitespace-only (spaces, tabs, newlines)

    Returns:
      (True, "Transcript is valid.") if non-empty and meaningful.
      (False, "<Error description>") if empty, None, or whitespace-only.
    """
    if transcript is None:
        return False, "Error: No transcript was produced (result is None)."

    if not isinstance(transcript, str):
        return False, "Error: Transcript must be a text string."

    # Strip removes leading/trailing whitespace (spaces, tabs, newlines)
    cleaned_text = transcript.strip()
    if len(cleaned_text) == 0:
        return False, "Error: Transcript is empty or contains only whitespace characters."

    return True, "Transcript is valid."


def get_safe_transcript_path(input_file_path: str, output_dir: str = "transcripts") -> str:
    """
    Generates a clean and safe transcript filename based on the input filename.
    Example: 'sample_audio/meeting.mp3' -> 'transcripts/meeting.txt'
    """
    base_name = os.path.splitext(os.path.basename(input_file_path))[0]
    return os.path.join(output_dir, f"{base_name}.txt")


def save_transcript(transcript: str, output_file_path: str) -> tuple[bool, str]:
    """
    Saves the transcript text to the specified text file.
    Creates parent directories if they do not exist.
    """
    try:
        output_dir = os.path.dirname(output_file_path)
        if output_dir and not os.path.exists(output_dir):
            os.makedirs(output_dir, exist_ok=True)

        with open(output_file_path, "w", encoding="utf-8") as f:
            f.write(transcript.strip() + "\n")

        return True, f"Transcript successfully saved to '{output_file_path}'."
    except Exception as e:
        return False, f"Error saving transcript to '{output_file_path}': {str(e)}"


def verify_saved_transcript(file_path: str, expected_transcript: str) -> tuple[bool, str]:
    """
    Verifies that a saved transcript file exists, is non-empty,
    and its content matches the expected generated transcript.
    """
    if not os.path.exists(file_path):
        return False, f"Error: Saved transcript file '{file_path}' does not exist on disk."

    if os.path.getsize(file_path) == 0:
        return False, f"Error: Saved transcript file '{file_path}' is empty (0 bytes)."

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            saved_content = f.read().strip()

        if saved_content != expected_transcript.strip():
            return False, "Error: Saved transcript content does not match the generated transcript."

        return True, f"Saved transcript '{file_path}' verified successfully."
    except Exception as e:
        return False, f"Error reading back saved transcript '{file_path}': {str(e)}"
