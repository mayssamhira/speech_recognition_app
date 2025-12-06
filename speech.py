import streamlit as st
import speech_recognition as sr
from deep_translator import GoogleTranslator

# --------------------------------------------------
# Page config
# --------------------------------------------------
st.set_page_config(page_title="Speech Recognition App", layout="wide", page_icon="🎤")

# --------------------------------------------------
# Sidebar
# --------------------------------------------------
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

# --------------------------------------------------
# Init
# --------------------------------------------------
recognizer = sr.Recognizer()
translator = GoogleTranslator()

if "recognized_text" not in st.session_state:
    st.session_state.recognized_text = ""

if "result" not in st.session_state:
    st.session_state.result = ""

# --------------------------------------------------
# Main UI
# --------------------------------------------------
st.title("🎤 Speech Recognition App")
st.markdown("### Convert your speech to text effortlessly!")

uploaded_audio = st.file_uploader(
    "📤 Upload an audio file (.wav)",
    type=["wav"]
)

# --------------------------------------------------
# Speech recognition from file
# --------------------------------------------------
if uploaded_audio is not None:
    with st.spinner("🔄 Processing audio..."):
        try:
            with sr.AudioFile(uploaded_audio) as source:
                audio = recognizer.record(source)
                # Detect language automatically
                text = recognizer.recognize_google(audio)
            
            st.success("✅ Audio processed successfully!")
            st.session_state.recognized_text = text
            st.session_state.result = text

        except sr.UnknownValueError:
            st.session_state.result = "⚠️ Sorry, I did not get that."
        except sr.RequestError:
            st.session_state.result = "❌ Speech Recognition service error."

# --------------------------------------------------
# Display result
# --------------------------------------------------
st.markdown("### 📝 Recognized Text")
st.text_area(
    "",
    value=st.session_state.recognized_text,
    height=150,
    disabled=True
)

# -------------------------------------------
# Function to save text into .txt
# -------------------------------------------
def convert_to_txt(text):
    return text.encode("utf-8")

# Show save button only if text is valid
if st.session_state.result != "⚠️ Sorry, I did not get that.":
    txt_data = convert_to_txt(st.session_state.result)
    st.download_button(
        label="💾Save as .txt",
        data=txt_data,
        file_name="Speech_Note.txt",
        mime="text/plain"
    )

# --------------------------------------------------
# Translation
# --------------------------------------------------
if st.button("🔁 Translate Text"):
    if st.session_state.result.strip():
        translated = GoogleTranslator(source='auto', target=dest_lang).translate(st.session_state.result)
        st.text_area("Translation Output", translated, height=150)
    else:
        st.warning("No text to translate yet!")

# --------------------------------------------------
# Clear
# --------------------------------------------------
if st.button("🗑️ Clear Text"):
    st.session_state.recognized_text = ""
    st.session_state.result = ""
    st.success("🧹 Cleared!")
