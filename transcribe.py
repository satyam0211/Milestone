"""
Simple Whisper Transcription Script
-----------------------------------
This script loads an audio file, uses OpenAI's Whisper model
to transcribe spoken audio to text, displays the transcript,
and saves the output to a text file.
"""

import os
import whisper

def main():
    # Step 1: Define the audio file path
    audio_path = os.path.join("sample_audio", "test_recording_1.wav")
    output_transcript_path = "transcript.txt"

    print("=" * 60)
    print("Starting Whisper Transcription")
    print(f"Audio File : {audio_path}")
    print("=" * 60)

    # Verify that the audio file exists
    if not os.path.exists(audio_path):
        print(f"Error: Audio file '{audio_path}' not found!")
        return

    # Step 2: Load the Whisper model
    # We use the 'base' model because it is lightweight, fast on CPU, and accurate for clear English speech.
    print("\nLoading Whisper model ('base')...")
    model = whisper.load_model("base")
    print("Model loaded successfully.")

    # Step 3: Transcribe the audio file
    print("\nTranscribing audio... (this may take a few seconds)")
    result = model.transcribe(audio_path, fp16=False)

    # Step 4: Extract and display the transcript text
    transcript_text = result["text"].strip()
    print("\n" + "=" * 60)
    print("Transcription Result:")
    print("=" * 60)
    print(transcript_text)
    print("=" * 60)

    # Step 5: Save the transcript to a text file
    with open(output_transcript_path, "w", encoding="utf-8") as f:
        f.write(transcript_text + "\n")
    print(f"\nTranscript successfully saved to: {output_transcript_path}")

if __name__ == "__main__":
    main()
