from fastapi import FastAPI  # type: ignore
from fastapi.responses import StreamingResponse  # type: ignore
from openai import OpenAI  # type: ignore

import os

app = FastAPI()

@app.get("/api/ping")
def ping():
    return {"status": "ok", "has_key": bool(os.getenv("OPENAI_API_KEY"))}

@app.get("/api")
def idea():
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return StreamingResponse(iter(["data: Error: OPENAI_API_KEY is not set.\n\n"]), media_type="text/event-stream")

    client = OpenAI(api_key=api_key)
    prompt = [ {"role": "user",
                "content": "Reply with a new business idea for AI Agents, formatted with headings, sub-headings and bullet points"} ]

    try:
        stream = client.chat.completions.create(model="gpt-4o-mini", messages=prompt, stream=True)
    except Exception as e:
        return StreamingResponse(iter([f"data: Error: {str(e)}\n\n"]), media_type="text/event-stream")

    def event_stream():
        try:
            for chunk in stream:
                text = chunk.choices[0].delta.content
                if text:
                    for line in text.split("\n"):
                        yield f"data: {line}\n"
                    yield "\n"
        except Exception as e:
            yield f"data: Error during stream: {str(e)}\n\n"

    return StreamingResponse(event_stream(), media_type="text/event-stream")