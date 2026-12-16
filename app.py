
from flask import Flask, request, jsonify

app = Flask(__name__)

users = {}
next_id = 1


# GET: Retrieve all users
@app.route('/users', methods=['GET'])
def get_users():
    return jsonify(list(users.values())), 200


# POST: Add a new user
@app.route('/users', methods=['POST'])
def add_user():
    global next_id

    data = request.get_json()

    if not data or 'name' not in data or 'email' not in data:
        return jsonify({'error': 'Name and email are required'}), 400

    user = {
        'id': next_id,
        'name': data['name'],
        'email': data['email']
    }

    users[next_id] = user
    next_id += 1

    return jsonify(user), 201


# PUT: Update an existing user
@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    if user_id not in users:
        return jsonify({'error': 'User not found'}), 404

    data = request.get_json()

    if not data or 'name' not in data or 'email' not in data:
        return jsonify({'error': 'Name and email are required'}), 400

    users[user_id]['name'] = data['name']
    users[user_id]['email'] = data['email']

    return jsonify(users[user_id]), 200


# DELETE: Remove a user
@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    if user_id not in users:
        return jsonify({'error': 'User not found'}), 404

    deleted_user = users.pop(user_id)

    return jsonify({
        'message': 'User deleted successfully',
        'user': deleted_user
    }), 200


if __name__ == '__main__':
    app.run(debug=True)
