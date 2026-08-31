"""
Validation Test Suite
---------------------
Tests the file validation module and the transcription pipeline
against valid audio/video, unsupported formats, missing files, and empty files.
"""

import os
from validator import validate_file
from transcribe import transcribe_file

def run_tests():
    print("=" * 70)
    print("RUNNING FILE VALIDATION & TRANSCRIPTION PIPELINE TESTS")
    print("=" * 70)

    test_cases = [
        {
            "name": "Test 1: Valid WAV Audio",
            "path": os.path.join("sample_audio", "test_recording_1.wav"),
            "expect_valid": True,
            "transcribe": True
        },
        {
            "name": "Test 2: Valid MP3 Audio",
            "path": os.path.join("sample_audio", "test_recording_1.mp3"),
            "expect_valid": True,
            "transcribe": True
        },
        {
            "name": "Test 3: Valid M4A Audio",
            "path": os.path.join("sample_audio", "test_recording_1.m4a"),
            "expect_valid": True,
            "transcribe": True
        },
        {
            "name": "Test 4: Valid MP4 Video",
            "path": os.path.join("sample_audio", "test_video.mp4"),
            "expect_valid": True,
            "transcribe": True
        },
        {
            "name": "Test 5: Unsupported File (.txt)",
            "path": os.path.join("sample_audio", "test_invalid.txt"),
            "expect_valid": False,
            "transcribe": False
        },
        {
            "name": "Test 6: Missing / Non-existent File",
            "path": os.path.join("sample_audio", "does_not_exist.wav"),
            "expect_valid": False,
            "transcribe": False
        },
        {
            "name": "Test 7: Empty File (0 bytes)",
            "path": os.path.join("sample_audio", "test_empty.wav"),
            "expect_valid": False,
            "transcribe": False
        },
    ]

    all_passed = True

    for tc in test_cases:
        print(f"\n>>> Running: {tc['name']}")
        print(f"    Path: {tc['path']}")
        
        is_valid, msg = validate_file(tc["path"])
        print(f"    Validation Result: is_valid={is_valid}, msg='{msg}'")

        if is_valid != tc["expect_valid"]:
            print(f"    [FAIL] Expected validity {tc['expect_valid']}, got {is_valid}")
            all_passed = False
        else:
            print(f"    [PASS] Validation matched expectation.")

        # If transcription is also requested to test pipeline integration
        if tc["transcribe"]:
            print(f"    Running transcription pipeline test...")
            transcript = transcribe_file(tc["path"])
            if transcript:
                print(f"    [PASS] Pipeline transcribed text: '{transcript}'")
            else:
                print(f"    [FAIL] Transcription failed unexpectedly.")
                all_passed = False

    print("\n" + "=" * 70)
    if all_passed:
        print("ALL VALIDATION AND PIPELINE INTEGRATION TESTS PASSED!")
    else:
        print("SOME TESTS FAILED.")
    print("=" * 70)

if __name__ == "__main__":
    run_tests()
