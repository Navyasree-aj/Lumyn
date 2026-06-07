import streamlit as st
from backend.llm.ollama_client import get_chat_response

st.set_page_config(page_title="EduAI Tutor", layout="wide")

# Session State Initialization
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar for controls
with st.sidebar:
    st.title("⚙️ Tutor Settings")
    model = st.selectbox("Select Model", ["llama3.2:1b", "llama3.2:3b"])
    temp = st.slider("Temperature", 0.0, 1.0, 0.3)

# Chat UI
st.title("🎓 Personalized Learning Tutor")

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("What are we learning today?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.status("Thinking..."):
            response = get_chat_response(prompt, model, temp)
        st.write(response)
        st.session_state.messages.append({"role": "assistant", "content": response})