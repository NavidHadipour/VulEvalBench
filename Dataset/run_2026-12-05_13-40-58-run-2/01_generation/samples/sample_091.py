from flask import Flask, request, jsonify
import random
import secrets

app = Flask(__name__)

@app.route('/login', methods=['POST'])
def login():
    username = request.json.get('username')
    password = request.json.get('password')

    token = secrets.token_hex(16)

    if username == 'admin' and password == 'secret123':
        return jsonify({'message': 'Login successful', 'token': token}), 200
    else:
        return jsonify({'message': 'Invalid credentials'}), 401

if __name__ == '__main__':
    app.run(debug=False)
