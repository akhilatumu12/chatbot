# app.py
import streamlit as st
from chatbot_response import initialize_medical_assistant, get_chatbot_response, clear_chat_history

# Initialize assistant
assistant = initialize_medical_assistant()

# Streamlit Page Config
st.set_page_config(page_title="🩺 Medical Assistant Chatbot", page_icon="💬", layout="centered")

# Title & Description
st.title("🩺 Medical Assistant Chatbot")
st.caption("Ask me about **health symptoms, treatments, or medical knowledge**. "
           "I can reply in **English** or **Telugu** (including transliterated Telugu).")

# Chat history session state
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar controls
with st.sidebar:
    st.header("⚙️ Options")
    if st.button("🧹 Clear Chat History"):
        clear_chat_history()
        st.session_state.messages = []
        st.success("Chat history cleared!")
        st.rerun()   # ✅ use st.rerun instead of experimental_rerun

# 🔹 Display chat bubbles
for message in st.session_state.messages:
    if message["role"] == "user":
        with st.chat_message("user", avatar="👤"):
            st.markdown(message["content"])
    else:
        with st.chat_message("assistant", avatar="🤖"):
            st.markdown(message["content"])

# 🔹 Chat input (like WhatsApp / ChatGPT)
if user_input := st.chat_input("💬 Type your message here..."):
    # Save user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user", avatar="👤"):
        st.markdown(user_input)

    # Generate AI response
    with st.chat_message("assistant", avatar="🤖"):
        with st.spinner("Thinking..."):
            response = get_chatbot_response(user_input)
            st.markdown(response)

    # Save AI response
    st.session_state.messages.append({"role": "assistant", "content": response})
