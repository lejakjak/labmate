import streamlit as st

from app.llm import generate_response, MODEL


st.set_page_config(
    page_title="LabMate AI",
    page_icon="🔬",
    layout="centered"
)


def render_activity(activity):

    if not activity:
        return

    with st.expander("AI Activity"):

        documents = activity.get("documents", [])
        tools = activity.get("tools", [])

        st.caption("Retrieved Documents")

        if documents:

            for document in documents:
                st.write(
                    f"📄 {document['source']}"
                )

                st.caption(
                    f"Cosine distance: "
                    f"{document['distance']:.4f}"
                )

        else:
            st.caption("Tidak ada dokumen ditemukan.")

        st.divider()

        st.caption("MCP Tool Execution")

        if tools:

            for tool in tools:

                status = "✓" if tool["success"] else "✗"

                st.write(
                    f"{status} {tool['name']}"
                )

                st.json(tool["arguments"])

                if tool["result"] is not None:
                    st.json(tool["result"])

        else:
            st.caption("Tidak ada MCP tool yang dipanggil.")

        st.divider()

        st.caption(
            f"Processing time: "
            f"{activity.get('processing_time', 0)} detik"
        )


st.title("LabMate AI")
st.caption("AI-powered Laboratory Information Assistant")


if "messages" not in st.session_state:
    st.session_state.messages = []


with st.sidebar:

    st.header("LabMate AI")

    st.caption(f"Model: {MODEL}")

    st.divider()

    st.write("Retrieval-Augmented Generation")
    st.write("Model Context Protocol")

    if st.button("New Chat", use_container_width=True):

        st.session_state.messages = []

        st.rerun()


st.caption(
    "Aplikasi demonstrasi menggunakan "
    "dokumen dan inventaris simulasi."
)


if not st.session_state.messages:

    st.write(
        "Selamat datang! Silakan tanyakan "
        "informasi seputar laboratorium."
    )


for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message["role"] == "assistant":

            render_activity(
                message.get("activity")
            )


question = st.chat_input(
    "Tanyakan sesuatu tentang laboratorium..."
)


if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner("LabMate sedang berpikir..."):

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
