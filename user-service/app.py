
from flask import Flask, jsonify

app = Flask(__name__)

users = [
    {"id": 1, "name": "Anna"},
    {"id": 2, "name": "Ivan"},
    {"id": 3, "name": "Maria"}
]


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "healthy", "service": "user-service"})


@app.route("/users", methods=["GET"])
def get_users():
    return jsonify(users)


@app.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    user = next((u for u in users if u["id"] == user_id), None)

    if user is None:
        return jsonify({"error": "User not found"}), 404

    return jsonify(user)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
