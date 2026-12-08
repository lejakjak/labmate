import streamlit as st
from app.llm import generate_response

# Page configuration
st.set_page_config(
    page_title="LabMate AI",
    page_icon="🔬",
    layout="centered"
)

# Header
st.title("LabMate AI")
st.caption("AI-powered Laboratory Information Assistant")

# Sidebar
with st.sidebar:
    st.header("LabMate AI")
    st.write("Laboratory Information Assistant")
    st.divider()
    st.caption("Model: Gemini 3.5 Flash-Lite")

    if st.button("New Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Welcome message
if not st.session_state.messages:
    st.write(
        "Selamat datang di LabMate AI! "
        "Silakan tanyakan informasi seputar laboratorium."
    )

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
question = st.chat_input(
    "Tanyakan sesuatu tentang laboratorium..."
)

if question:

    # Save user message
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    # Generate AI response
    with st.chat_message("assistant"):
        with st.spinner("LabMate sedang berpikir..."):
            try:
                answer = generate_response(question)
            except Exception:
                answer = (
                    "Maaf, terjadi kendala saat menghubungi AI. "
                    "Silakan coba kembali."
                )

        st.markdown(answer)

    # Save assistant message
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })
