MAX_HISTORY = 6


def build_history(messages):

    if not messages:
        return "Belum ada riwayat percakapan."

    recent_messages = messages[-MAX_HISTORY:]

    history = []

    for message in recent_messages:

        role = (
            "Pengguna"
            if message["role"] == "user"
            else "LabMate AI"
        )

        history.append(
            f"{role}: {message['content']}"
        )

    return "\n".join(history)
