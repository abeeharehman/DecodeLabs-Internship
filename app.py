from flask import Flask, render_template, request, Response, stream_with_context, session
from groq import Groq
from dotenv import load_dotenv
import os
import json

load_dotenv()

app = Flask(__name__)
app.secret_key = os.urandom(24)

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


@app.route("/")
def home():
    if "memory" not in session:
        session["memory"] = []
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message", "").strip()

    if not user_message:
        return {"error": "Empty message"}, 400

    # Get this user's memory
    memory = session.get("memory", [])

    # Append user message
    memory.append({"role": "user", "content": user_message})

    # FIFO sliding window
    if len(memory) > 20:
        memory = memory[2:]

    # Call Groq and collect FULL reply first
    full_reply = ""

    stream = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=memory,
        stream=True
    )

    for chunk in stream:
        token = chunk.choices[0].delta.content
        if token:
            full_reply += token

    # Now save complete memory to session BEFORE responding
    memory.append({"role": "assistant", "content": full_reply})
    session["memory"] = memory
    session.modified = True  # force Flask to save session

    # Now stream the reply word by word to frontend
    def generate():
        words = full_reply.split(" ")
        for i, word in enumerate(words):
            token = word if i == len(words) - 1 else word + " "
            yield f"data: {json.dumps({'token': token})}\n\n"
        yield f"data: {json.dumps({'done': True})}\n\n"

    return Response(
        stream_with_context(generate()),
        mimetype="text/event-stream"
    )


@app.route("/clear", methods=["POST"])
def clear():
    session["memory"] = []
    session.modified = True
    return {"status": "cleared"}


if __name__ == "__main__":
    app.run(debug=True)