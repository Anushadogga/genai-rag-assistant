from flask import Flask, request, jsonify, render_template
from rag import build_vector_store, retrieve_chunks

app = Flask(__name__)

conversation_history = {}

# Build vector database from docs.json
build_vector_store()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/chat", methods=["POST"])
def chat():
    try:

        data = request.json
        session_id = data.get("sessionId")
        message = data.get("message")

        if not session_id or not message:
            return jsonify({"error": "Invalid request"}), 400

        # Initialize session history
        if session_id not in conversation_history:
            conversation_history[session_id] = []

        # Retrieve relevant chunks
        chunks, scores = retrieve_chunks(message)

        if not chunks:
            return jsonify({
                "reply": "Sorry, I do not have enough information to answer that question.",
                "tokensUsed": 0,
                "retrievedChunks": 0
            })

        # Use retrieved chunk as answer
        reply = chunks[0]

        # Save conversation history
        conversation_history[session_id].append({
            "user": message,
            "assistant": reply
        })

        return jsonify({
            "reply": reply,
            "tokensUsed": 0,
            "retrievedChunks": len(chunks)
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)