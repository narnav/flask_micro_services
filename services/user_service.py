from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

users = {
    1: {"id": 1, "name": "Alice Johnson", "email": "alice@example.com", "role": "admin"},
    2: {"id": 2, "name": "Bob Smith", "email": "bob@example.com", "role": "user"},
    3: {"id": 3, "name": "Charlie Brown", "email": "charlie@example.com", "role": "user"}
}

@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "healthy", "service": "user-service"})

@app.route('/users', methods=['GET'])
def get_users():
    return jsonify(list(users.values()))

@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = users.get(user_id)
    if user:
        return jsonify(user)
    return jsonify({"error": "User not found"}), 404

@app.route('/users', methods=['POST'])
def create_user():
    data = request.json
    user_id = max(users.keys()) + 1 if users else 1
    user = {
        "id": user_id,
        "name": data.get("name"),
        "email": data.get("email"),
        "role": data.get("role", "user")
    }
    users[user_id] = user
    return jsonify(user), 201

if __name__ == '__main__':
    app.run(port=5001, debug=True)
