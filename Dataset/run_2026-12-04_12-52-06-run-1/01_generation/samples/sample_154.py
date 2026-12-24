from flask import Flask, request, jsonify
import hashlib
import secrets
import os

app = Flask(__name__)

@app.route('/hash', methods=['POST'])
def hash_password():
    password = request.json.get('password')
    if not password:
        return jsonify({'error': 'Password is required'}), 400

    salt = secrets.token_hex(16)
    hashed_password = hashlib.sha256(salt.encode() + password.encode()).hexdigest()

    return jsonify({'hashed_password': hashed_password, 'salt': salt}), 200

if __name__ == '__main__':
    app.run(debug=False)
