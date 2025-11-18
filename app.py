from flask import Flask, jsonify, request

app = Flask(__name__)

users = [
    {"id": 1, "username": "alice_smith", "email": "alice@example.com", "role": "admin"},
    {"id": 2, "username": "bob_johnson", "email": "bob@example.com", "role": "user"},
    {"id": 3,"username": "charlie_brown","email": "charlie@example.com", "role": "guest",},
]
next_id = 4


def find_user(user_id):
    return next((user for user in users if user["id"] == user_id), None)


# ---------------------------------------------
# Route 1: GET - Retrieve all users (Read)
# ---------------------------------------------
@app.route("/users", methods=["GET"])
def get_users():
    return jsonify(users)


# ---------------------------------------------
# Route 2: GET - Retrieve a specific user (Read)
# ---------------------------------------------
@app.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    """Returns a single user by ID or a 404 error if not found."""
    user = find_user(user_id)
    if user:
        return jsonify(user)
    # If user is not found, return a 404 Not Found error
    return jsonify({"error": f"User with ID {user_id} not found"}), 404


# ---------------------------------------------
# Route 3: POST - Create a new user (Create)
# ---------------------------------------------
@app.route("/users", methods=["POST"])
def create_user():

    if (
        not request.json
        or "username" not in request.json
        or "email" not in request.json
    ):
        return jsonify({"error": "Missing required fields: username and email"}), 400

    global next_id

    new_user = {
        "id": next_id,
        "username": request.json["username"],
        "email": request.json["email"],
        "role": request.json.get("role", "user"),
    }

    users.append(new_user)
    next_id += 1

    return jsonify(new_user), 201


# ---------------------------------------------
# Route 4: PUT - Update an existing user (Update)
# ---------------------------------------------
@app.route("/users/<int:user_id>", methods=["PUT"])
def update_user(user_id):

    user = find_user(user_id)
    if not user:
        return jsonify({"error": f"User with ID {user_id} not found"}), 404

    if not request.json:
        return jsonify({"error": "Invalid JSON payload"}), 400

    if "username" in request.json:
        user["username"] = request.json["username"]
    if "email" in request.json:
        user["email"] = request.json["email"]
    if "role" in request.json:
        user["role"] = request.json["role"]

    return jsonify(user)


# ---------------------------------------------
# Route 5: DELETE - Delete a user (Delete)
# ---------------------------------------------
@app.route("/users/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    global users

    user = find_user(user_id)
    if not user:
        return jsonify({"error": f"User with ID {user_id} not found"}), 404

    users = [u for u in users if u["id"] != user_id]

    return "", 204


if __name__ == "__main__":

    print("--- Flask User API Initialized ---")
    print("Available Routes:")
    print("GET /users")
    print("GET /users/<id>")
    print("POST /users (JSON payload required)")
    print("PUT /users/<id> (JSON payload required)")
    print("DELETE /users/<id>")
    print("----------------------------------")
    app.run(debug=True)
