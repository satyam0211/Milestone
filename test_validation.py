"""
Complete Validation & Verification Test Suite
---------------------------------------------
Tests:
1. Input File Validation (existence, non-empty, supported formats)
2. Transcript Content Validation (None, empty, whitespace-only, valid)
3. Safe Transcript Path Generation
4. Transcript Saving & Read-back Verification
5. Full End-to-End Transcription & Verification Pipeline
"""

import os
from validator import (
    validate_file,
    validate_transcript,
    get_safe_transcript_path,
    save_transcript,
    verify_saved_transcript,
)
from transcribe import transcribe_file


def run_tests():
    print("=" * 70)
    print("RUNNING COMPREHENSIVE VALIDATION & VERIFICATION TEST SUITE")
    print("=" * 70)

    all_passed = True

    # -------------------------------------------------------------
    # SECTION 1: Input File Validation Tests
    # -------------------------------------------------------------
    print("\n--- SECTION 1: Input File Validation Tests ---")
    input_test_cases = [
        ("Valid WAV", os.path.join("sample_audio", "test_recording_1.wav"), True),
        ("Valid MP3", os.path.join("sample_audio", "test_recording_1.mp3"), True),
        ("Valid M4A", os.path.join("sample_audio", "test_recording_1.m4a"), True),
        ("Valid MP4", os.path.join("sample_audio", "test_video.mp4"), True),
        ("Unsupported .txt", os.path.join("sample_audio", "test_invalid.txt"), False),
        ("Missing file", os.path.join("sample_audio", "non_existent.wav"), False),
        ("Empty file (0B)", os.path.join("sample_audio", "test_empty.wav"), False),
    ]

    for name, path, expected in input_test_cases:
        is_valid, msg = validate_file(path)
        status = "PASS" if is_valid == expected else "FAIL"
        print(f"[{status}] {name:20} -> is_valid={is_valid} ({msg})")
        if is_valid != expected:
            all_passed = False

    # -------------------------------------------------------------
    # SECTION 2: Transcript Content Validation Tests
    # -------------------------------------------------------------
    print("\n--- SECTION 2: Transcript Content Validation Tests ---")
    transcript_test_cases = [
        ("Valid Text", "This is a valid meeting transcript.", True),
        ("None Input", None, False),
        ("Empty String", "", False),
        ("Spaces Only", "     ", False),
        ("Tabs and Newlines", "\n\t  \n", False),
    ]

    for name, sample_text, expected in transcript_test_cases:
        is_valid, msg = validate_transcript(sample_text)
        status = "PASS" if is_valid == expected else "FAIL"
        print(f"[{status}] {name:20} -> is_valid={is_valid} ({msg})")
        if is_valid != expected:
            all_passed = False

    # -------------------------------------------------------------
    # SECTION 3: Safe Transcript Path Tests
    # -------------------------------------------------------------
    print("\n--- SECTION 3: Safe Path Generation Tests ---")
    path_cases = [
        ("sample_audio/test_recording_1.wav", os.path.join("transcripts", "test_recording_1.txt")),
        ("sample_audio/test_video.mp4", os.path.join("transcripts", "test_video.txt")),
    ]
    for in_path, expected_out in path_cases:
        actual_out = get_safe_transcript_path(in_path)
        status = "PASS" if actual_out == expected_out else "FAIL"
        print(f"[{status}] In: '{in_path}' -> Out: '{actual_out}'")
        if actual_out != expected_out:
            all_passed = False

    # -------------------------------------------------------------
    # SECTION 4: Transcript Saving & Verification Tests
    # -------------------------------------------------------------
    print("\n--- SECTION 4: Transcript Saving & Verification Tests ---")
    test_save_path = os.path.join("transcripts", "test_sample_save.txt")
    test_content = "This is a verified test transcript for save testing."

    # Test saving
    is_saved, save_msg = save_transcript(test_content, test_save_path)
    print(f"[{'PASS' if is_saved else 'FAIL'}] Save Test: {save_msg}")
    if not is_saved:
        all_passed = False

    # Test reading back and verifying matching content
    is_verified, verify_msg = verify_saved_transcript(test_save_path, test_content)
    print(f"[{'PASS' if is_verified else 'FAIL'}] Verification Match Test: {verify_msg}")
    if not is_verified:
        all_passed = False

    # Test verification failure on mismatched content
    is_mismatch_detected, mismatch_msg = verify_saved_transcript(test_save_path, "Different unexpected content")
    print(f"[{'PASS' if not is_mismatch_detected else 'FAIL'}] Verification Mismatch Test: {mismatch_msg}")
    if is_mismatch_detected:
        all_passed = False

    # -------------------------------------------------------------
    # SECTION 5: End-to-End Pipeline Execution
    # -------------------------------------------------------------
    print("\n--- SECTION 5: End-to-End Pipeline Execution ---")
    e2e_audio = os.path.join("sample_audio", "test_recording_1.wav")
    transcript = transcribe_file(e2e_audio)
    if transcript:
        print(f"\n[PASS] Pipeline Completed Successfully!")
        print(f"Spoken Sentence : 'Hello, this is a test recording for the meeting transcription project.'")
        print(f"Generated Text  : '{transcript}'")
    else:
        print("\n[FAIL] Pipeline Execution Failed.")
        all_passed = False

    print("\n" + "=" * 70)
    if all_passed:
        print("ALL VALIDATION, SAVING, AND VERIFICATION TESTS PASSED (100% SUCCESS)!")
    else:
        print("SOME TESTS FAILED.")
    print("=" * 70)


if __name__ == "__main__":
    run_tests()
