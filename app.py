"""
Streamlit Meeting Transcription Web Application
------------------------------------------------
Provides a web user interface for uploading audio/video recordings,
validating input files, triggering Whisper transcription, and displaying
the verified text transcript.
"""

import os
import streamlit as st
from validator import SUPPORTED_FORMATS, validate_file
from transcribe import transcribe_file

# Set up page configuration
st.set_page_config(
    page_title="Meeting Transcription App",
    page_icon="🎙️",
    layout="centered"
)


def main():
    st.title("🎙️ Meeting Transcription App")
    st.write("Upload an audio or video recording from your meeting to generate a verified text transcript using Whisper.")

    st.markdown("---")

    # File Uploader Widget
    st.subheader("1. Select a Meeting Recording")

    # Clean list of allowed extensions (without leading dots) for Streamlit file uploader
    allowed_types = [ext.lstrip(".") for ext in sorted(SUPPORTED_FORMATS)]

    uploaded_file = st.file_uploader(
        "Choose an audio or video file",
        type=allowed_types,
        help=f"Supported formats: {', '.join(sorted(SUPPORTED_FORMATS))}"
    )

    if uploaded_file is not None:
        st.info(f"📁 Selected file: **{uploaded_file.name}** ({uploaded_file.size / 1024:.1f} KB)")

    # Transcribe Button
    st.subheader("2. Run Transcription")
    transcribe_clicked = st.button("🚀 Transcribe", type="primary", use_container_width=True)

    if transcribe_clicked:
        if uploaded_file is None:
            st.warning("⚠️ Please select or upload a meeting recording first.")
            return

        # Save uploaded file temporarily to disk so our validator and Whisper can inspect it
        temp_dir = "temp_uploads"
        os.makedirs(temp_dir, exist_ok=True)
        temp_file_path = os.path.join(temp_dir, uploaded_file.name)

        with open(temp_file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

        # Step 1: Input Validation Check using existing validator
        is_valid, val_msg = validate_file(temp_file_path)
        if not is_valid:
            st.error(f"❌ Validation Error: {val_msg}")
            return

        # Step 2: Processing Status & Whisper Transcription
        with st.spinner("⏳ Transcribing audio with Whisper model... Please wait."):
            transcript = transcribe_file(temp_file_path, model_name="base", save_output=True)

        if transcript:
            st.success("✅ Transcription completed and verified successfully!")

            st.subheader("3. Transcript Output")
            st.text_area("Generated Transcript", value=transcript, height=220)

            # Download Button for the transcript
            st.download_button(
                label="📥 Download Transcript (.txt)",
                data=transcript,
                file_name=f"{os.path.splitext(uploaded_file.name)[0]}_transcript.txt",
                mime="text/plain"
            )
        else:
            st.error("❌ Transcription failed or produced an invalid transcript. Please check the logs.")


if __name__ == "__main__":
    main()
