"""
File Validation Module
----------------------
This module provides reusable validation logic for checking audio and video files
before they are processed by Whisper.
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
