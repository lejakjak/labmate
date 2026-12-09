from contextvars import ContextVar

activity_context = ContextVar(
    "activity_context",
    default=None
)


def start_activity():
    activity = {
        "documents": [],
        "tools": [],
        "processing_time": 0
    }

    activity_context.set(activity)

    return activity


def record_documents(documents):
    activity = activity_context.get()

    if activity is not None:
        activity["documents"] = [
            {
                "source": doc["source"],
                "page": doc["page"],
                "distance": doc["distance"]
            }
            for doc in documents
        ]


def record_tool(name, arguments, result, success=True):
    activity = activity_context.get()

    if activity is not None:
        activity["tools"].append({
            "name": name,
            "arguments": arguments,
            "result": result,
            "success": success
        })


def finish_activity(processing_time):
    activity = activity_context.get()

    if activity is not None:
        activity["processing_time"] = round(
            processing_time, 2
        )

    return activity


def clear_activity():
    activity_context.set(None)
