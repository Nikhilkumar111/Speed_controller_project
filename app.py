import os
import warnings
# 1. Suppress warnings for a clean UI
warnings.filterwarnings("ignore")
# 2. Critical DLL fix
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"

import streamlit as st
from streamlit_mic_recorder import mic_recorder
from stt import speech_to_text
from tts import text_to_speech
from audio_utils import change_speed

OUTPUT_DIR = "outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)

RAW_AUDIO = os.path.join(OUTPUT_DIR, "raw_input.wav")
SPEED_AUDIO = os.path.join(OUTPUT_DIR, "speed_input.wav")
TTS_AUDIO = os.path.join(OUTPUT_DIR, "tts.wav")

st.set_page_config(page_title="Voice Speed Controller", layout="centered")
st.title("🎙️ Voice Speed Controller")

speed = st.slider("🎚 Select Input Speed", 0.5, 2.0, 1.0, 0.1)

audio = mic_recorder(
    start_prompt="🎤 Start Recording",
    stop_prompt="🛑 Stop Recording",
    just_once=False,
    use_container_width=True
)

if audio:
    with open(RAW_AUDIO, "wb") as f:
        f.write(audio["bytes"])

    success = False
    with st.spinner("🎚 Changing Speed..."):
        try:
            change_speed(RAW_AUDIO, SPEED_AUDIO, speed)
            st.audio(SPEED_AUDIO)
            success = True
        except Exception as e:
            st.error(f"Speed Error: {e}")

    if success:
        with st.spinner("📝 Transcribing..."):
            text = speech_to_text(SPEED_AUDIO)
            if text:
                st.text_area("Recognized Text", text, height=100)
                
                with st.spinner("🔊 Generating AI Voice..."):
                    text_to_speech(text, TTS_AUDIO)
                    st.audio(TTS_AUDIO)
                    with open(TTS_AUDIO, "rb") as f:
                        st.download_button("⬇️ Download Result", f, file_name="output.wav")