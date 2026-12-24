from flask import Flask, request, jsonify
import hashlib

app = Flask(__name__)

@app.route('/encrypt', methods=['POST'])
def encrypt_data():
    data = request.json
    password = request.json.get('password')
    if not password:
        return jsonify({'error': 'Password is required'}), 400

    hashed_password = hashlib.md5(password.encode()).hexdigest()

    return jsonify({'hashed_password': hashed_password})
