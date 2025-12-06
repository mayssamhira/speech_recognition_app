🎤 Speech Recognition & Translation App

A Streamlit web application that converts uploaded .wav audio files into text and automatically translates them into multiple languages using Google Speech Recognition and NLP tools.

✅ Cloud compatible
✅ No microphone required
✅ Clean UX & deployable

🚀 Features

Upload and preview .wav audio files

Speech-to-text conversion using Google Speech Recognition

Automatic language detection

Automatic translation into multiple languages

Download recognized text as a .txt file

User-friendly Streamlit interface

Compatible with Streamlit Cloud (no system-level dependencies)

🛠️ Tech Stack

Python

Streamlit

SpeechRecognition

Googletrans (Google Translate API)

✅ Requirements

Python 3.8+

Internet connection (used for speech recognition & translation)

.wav audio file for input

⚠️ Microphone and PyAudio are not required

📦 Installation

Clone this repository:

git clone <repository-url>
cd speech-recognition-app


Install dependencies:

pip install -r requirements.txt

▶️ Usage

Run the application:

streamlit run app.py


Open the local URL displayed in the terminal
(usually http://localhost:8501)

Upload a .wav audio file

The app will automatically:

Convert speech to text

Detect the spoken language

Translate the text to the selected language

Download the recognized text as a .txt file if needed

📁 Input Format

Supported audio format: .wav

Clear audio and minimal background noise recommended for best results

🧠 Notes

The app uses Google’s online speech recognition service.

Accuracy depends on audio quality and pronunciation.

This architecture avoids microphone usage to ensure cloud deployment compatibility.

📌 Future Improvements

Support additional audio formats (.mp3, .ogg)

Add confidence scores for speech recognition

Enable real-time audio recording using browser APIs

Improve multilingual UX

👤 Author

Developed as part of a data & AI portfolio project to demonstrate skills in:
Python, NLP, Streamlit, and cloud-ready application design.