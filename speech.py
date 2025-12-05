import streamlit as st
import speech_recognition as sr
from googletrans import Translator

# Streamlit app configuration
st.set_page_config(page_title="Speech Recognition App", layout="wide", page_icon="🎤")

# Sidebar for settings
with st.sidebar:
    st.header("🌐 Language Settings")
    language = st.selectbox("Choose Input Language", ["en-US", "fr-FR", "ar-TN", "es-ES", "de-DE", "ar-SA"])
    dest_lang = st.selectbox("Choose Destination Language for Translation", ["en", "fr", "ar", "es", "de"])

    with st.expander("ℹ️ How to get best results"):
        st.write("""
        1. **Use headset microphone** for clarity
        2. **Speak in complete sentences**
        3. **Avoid background noise**
        4. **Check internet connection**
        5. **Try different languages**

        **Supported languages:**
        - English (en-US)
        - French (fr-FR)
        - Spanish (es-ES)
        - German (de-DE)
        - Arabic (ar)
        """)

# Define speech recognition function
def recognize_speech(language):
    r = sr.Recognizer()
    with sr.Microphone() as source:
        st.info("🎙️ Listening... Please speak into the microphone.")
        audio = r.listen(source)
        try:
            text = r.recognize_google(audio, language=language)
            return text
        except sr.UnknownValueError:
            return "❌ Sorry, I could not understand the audio."
        except sr.RequestError:
            return "❌ Sorry, there was an error with the speech recognition service."

# Main app
st.title("🎤 Speech Recognition App")
st.markdown("### Convert your speech to text effortlessly!")

# Initialize session state for recognized text
if 'recognized_text' not in st.session_state:
    st.session_state.recognized_text = ""

# Initialize session state for result
if "result" not in st.session_state:
    st.session_state.result = ""

# -------------------------------------------
# Function to save text into .txt
# -------------------------------------------
def convert_to_txt(text):
    return text.encode("utf-8")

# Initialize translator
translator = Translator()

col1, col2 = st.columns(2)

with col1:
    if st.button("🎙️ Start Recording", use_container_width=True):
        with st.spinner("🔄 Recording..."):
            recognized_text = recognize_speech(language)
        st.success("✅ Recording complete!")
        st.session_state.recognized_text = recognized_text
        st.session_state.result = recognized_text

with col2:
    if st.button("🗑️ Clear Text", use_container_width=True):
        st.session_state.recognized_text = ""
        st.success("🧹 Text cleared!")

# Display recognized text
st.markdown("### 📝 Recognized Text:")
st.text_area("", value=st.session_state.recognized_text, height=150, disabled=True)

# Show save button only if text is valid
if st.session_state.result not in ["❌ Sorry, I could not understand the audio.", "❌ Sorry, there was an error with the speech recognition service."]:
    txt_data = convert_to_txt(st.session_state.result)
    st.download_button(
        label="💾Save as .txt",
        data=txt_data,
        file_name="Speech_Note.txt",
        mime="text/plain"
    )

    if st.button("🔁 Translate Text"):
        if st.session_state.result.strip():
            translated = translator.translate(st.session_state.result, dest=dest_lang).text
            st.text_area("Translation Output", translated, height=150)
        else:
            st.warning("No text to translate yet!")
