
from flask import Flask, jsonify, request

app = Flask(__name__)

DEMO_TOKEN = "lab6-demo-token"


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "healthy", "service": "auth-service"})


@app.route("/auth", methods=["POST"])
def authenticate():
    data = request.get_json(silent=True) or {}
    token = data.get("token")

    if token == DEMO_TOKEN:
        return jsonify({"authenticated": True}), 200

    return jsonify({"authenticated": False}), 401


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
