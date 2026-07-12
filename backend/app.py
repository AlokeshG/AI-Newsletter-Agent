from flask import Flask, jsonify
from flask_cors import CORS

from graph import newsletter_graph

app = Flask(__name__)
CORS(app)


@app.route("/")
def home():
    return "AI Newsletter Agent Backend Running 🚀"


@app.route("/generate", methods=["POST"])
def generate():

    initial_state = {
        "goal": "Create a weekly newsletter on latest AI Agent news."
    }

    result = newsletter_graph.invoke(initial_state)

    return jsonify({
        "newsletter": result["newsletter"],
        "review": result["reviewed_newsletter"]
    })


if __name__ == "__main__":
    app.run(debug=True)