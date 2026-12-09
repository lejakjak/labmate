import streamlit as st
from pathlib import Path

from app.llm import generate_response, MODEL

st.set_page_config(
    page_title="LabMate AI",
    page_icon=":material/science:",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_DIR = Path(__file__).resolve().parent


def load_css():
    css_path = BASE_DIR / "assets" / "style.css"

    if css_path.exists():
        css = css_path.read_text(encoding="utf-8")

        st.markdown(
            f"<style>{css}</style>",
            unsafe_allow_html=True
        )


load_css()


if "messages" not in st.session_state:
    st.session_state.messages = []


def render_activity(activity):

    if not activity:
        return

    documents = activity.get("documents", [])
    tools = activity.get("tools", [])

    with st.expander("AI activity"):

        st.caption("Retrieved documents")

        if documents:
            for document in documents:
                st.text(document["source"])

                st.caption(
                    f"Distance: "
                    f"{document['distance']:.4f}"
                )
        else:
            st.caption("No documents retrieved.")

        st.divider()

        st.caption("MCP tool execution")

        if tools:
            for tool in tools:

                status = (
                    "Success"
                    if tool["success"]
                    else "Failed"
                )

                st.text(
                    f"{tool['name']} — {status}"
                )

                st.json(tool["arguments"])

                if tool["result"] is not None:
                    st.json(tool["result"])

        else:
            st.caption("No MCP tools called.")

        st.divider()

        st.caption(
            f"Processing time: "
            f"{activity.get('processing_time', 0)}s"
        )


# Sidebar
with st.sidebar:

    st.markdown(
        '<div class="brand">labmate.</div>',
        unsafe_allow_html=True
    )

    st.caption("Laboratory AI assistant")

    if st.button(
        "New chat",
        icon=":material/add:",
        use_container_width=True
    ):
        st.session_state.messages = []
        st.rerun()

    st.markdown(
        '<div class="section-label">WORKSPACE</div>',
        unsafe_allow_html=True
    )

    st.write(
        ":material/chat_bubble_outline: "
        "Laboratory assistant"
    )

    st.markdown(
        '<div class="section-label">'
        'KNOWLEDGE SOURCES'
        '</div>',
        unsafe_allow_html=True
    )

    st.write(":material/description: Knowledge base")
    st.write(":material/database: Inventory database")

    st.divider()

    st.caption("MODEL")
    st.write(MODEL)

    st.divider()

    st.write("lejakjak")
    st.caption("Capstone Project 2026")
    st.caption("Simulated laboratory data")


# Welcome state
suggested_question = None

if not st.session_state.messages:

    st.markdown(
        '<div class="welcome-space"></div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="welcome-logo">⚛</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="welcome-heading">'
        'What are we exploring today?'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="welcome-description">'
        'Your laboratory, one question away.'
        '</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:

        if st.button(
            "Explore procedures",
            icon=":material/menu_book:",
            use_container_width=True
        ):
            suggested_question = (
                "Bagaimana prosedur penggunaan ESP32?"
            )

        if st.button(
            "Laboratory hours",
            icon=":material/schedule:",
            use_container_width=True
        ):
            suggested_question = (
                "Kapan laboratorium beroperasi?"
            )

    with col2:

        if st.button(
            "Check equipment",
            icon=":material/inventory_2:",
            use_container_width=True
        ):
            suggested_question = (
                "Apa saja alat yang tersedia "
                "di laboratorium?"
            )

        if st.button(
            "Troubleshoot",
            icon=":material/build:",
            use_container_width=True
        ):
            suggested_question = (
                "Apa yang harus dilakukan "
                "jika upload ESP32 gagal?"
            )

    st.markdown(
        '<div class="simulation-note">'
        'Research prototype · Simulated laboratory data'
        '</div>',
        unsafe_allow_html=True
    )


# Display conversation
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message["role"] == "assistant":

            render_activity(
                message.get("activity")
            )


# Chat input
typed_question = st.chat_input(
    "Ask LabMate anything..."
)

question = typed_question or suggested_question


# Generate response
if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner("LabMate is working..."):

            try:

                result = generate_response(
                    question,
                    st.session_state.messages[:-1]
                )

                answer = result["answer"]
                activity = result["activity"]

            except Exception:

                answer = (
                    "Maaf, terjadi kendala saat "
                    "memproses pertanyaan."
                )

                activity = None

        st.markdown(answer)

        render_activity(activity)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer,
        "activity": activity
    })

    st.rerun()
