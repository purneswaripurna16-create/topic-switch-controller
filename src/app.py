from flask import Flask, request, jsonify
from topic_controller import TopicSwitchController

app = Flask(__name__)

controller = TopicSwitchController()


@app.route("/")
def home():
    return "Topic Switching Controller Running"


@app.route("/chat", methods=["POST"])
def chat():
    data = request.json

    user_input = data.get("message", "")

    result = controller.process_input(user_input)

    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True)