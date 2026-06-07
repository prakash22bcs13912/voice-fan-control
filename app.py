import streamlit as st
import speech_recognition as sr
import time

# --- Fan State ---
if "fan_state" not in st.session_state:
    st.session_state.fan_state = "OFF"
if "log" not in st.session_state:
    st.session_state.log = []

# --- Page Config ---
st.set_page_config(page_title="Voice Fan Control", page_icon="🌀")

# --- Title ---
st.title("🌀 Voice-Controlled Fan System")
st.markdown("Just say **'hey fan turn on'** or **'hey fan turn off'**")

# --- Fan Status Display ---
if st.session_state.fan_state == "ON":
    st.success("## 🟢 Fan is ON")
    st.image("https://media.giphy.com/media/l0HlBO7eyXzSZkJri/giphy.gif", width=200)
else:
    st.error("## 🔴 Fan is OFF")

# --- Command Detection ---
def detect_command(command):
    on_keywords = ["turn on", "fan on", "switch on", "start fan", "please turn on", "fan is on", "fan please turn on"]
    off_keywords = ["turn off", "fan off", "switch off", "stop fan", "please turn off", "fan is off", "fan please turn off"]
    for kw in on_keywords:
        if kw in command:
            return "ON"
    for kw in off_keywords:
        if kw in command:
            return "OFF"
    return None

# --- Always Listening ---
st.info("🎤 Always listening... Just speak!")

recognizer = sr.Recognizer()

try:
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        audio = recognizer.listen(source, timeout=5, phrase_time_limit=4)
        command = recognizer.recognize_google(audio).lower()
        st.write(f"📢 You said: **{command}**")

        result = detect_command(command)
        if result == "ON":
            st.session_state.fan_state = "ON"
            st.session_state.log.append(f"✅ Fan turned ON — '{command}'")
        elif result == "OFF":
            st.session_state.fan_state = "OFF"
            st.session_state.log.append(f"🛑 Fan turned OFF — '{command}'")
        else:
            st.session_state.log.append(f"⚠️ Unknown: '{command}'")

except sr.WaitTimeoutError:
    pass
except sr.UnknownValueError:
    pass
except sr.RequestError:
    st.error("🌐 Internet required!")

time.sleep(0.5)
st.rerun()

# --- Command Log ---
if st.session_state.log:
    st.markdown("---")
    st.markdown("### 📋 Command History")
    for entry in reversed(st.session_state.log):
        st.write(entry)