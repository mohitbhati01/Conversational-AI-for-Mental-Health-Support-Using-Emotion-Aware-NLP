import streamlit as st
from emotion_model import detect_emotion
from chatbot_logic import generate_response
from safety_filter import check_crisis, crisis_response

st.set_page_config(page_title="Mental Health Support Chatbot")

st.title("🧠 Mental Health Support Chatbot")
st.write("This chatbot understands your emotions and responds empathetically.")

user_input = st.text_area("How are you feeling today?")

if st.button("Send"):
    if user_input.strip() == "":
        st.warning("Please enter some text.")
    else:
        if check_crisis(user_input):
            st.error(crisis_response())
        else:
            emotion, confidence = detect_emotion(user_input)
            reply = generate_response(emotion)

            st.success(f"**Detected Emotion:** {emotion} (Confidence: {confidence})")
            st.write("**Chatbot:**")
            st.info(reply)
