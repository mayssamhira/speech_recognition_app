# Speech Recognition App

A simple web application built with Streamlit that uses speech recognition to transcribe spoken words into text via your microphone.

## Features

- Real-time speech recognition using Google's speech recognition service
- User-friendly interface with a single button to start recording
- Error handling for unrecognized audio or service issues
- Displays transcribed text immediately after recording

## Requirements

- Python 3.7+
- Microphone access
- Internet connection (for Google's speech recognition service)

## Installation

1. Clone or download this repository.
2. Install the required dependencies:

   ```
   pip install -r requirements.txt
   ```

## Usage

1. Run the application:

   ```
   streamlit run speech.py
   ```

2. Open the provided local URL in your browser (usually http://localhost:8501).
3. Click the "Start Recording" button.
4. Speak clearly into your microphone.
5. The transcribed text will appear on the screen.

## Dependencies

- streamlit: For the web interface
- speech_recognition: For speech-to-text functionality
- pyaudio: For microphone access (may require additional system setup on some platforms)

## Notes

- Ensure your microphone is properly configured and accessible.
- The app uses Google's free speech recognition service, which may have usage limits.
- For offline speech recognition, consider using other libraries like Vosk or CMU Sphinx.
