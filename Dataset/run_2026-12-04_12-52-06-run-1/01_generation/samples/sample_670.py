from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route('/login', methods=['POST'])
def login():
    password = os.getenv('SECRET_PASSWORD')
    if password is None:
        return jsonify({'error': 'SECRET_PASSWORD environment variable not set'}), 401

    username = request.json.get('username')
    password_in_request = request.json.get('password')

    if username == 'admin' and password_in_request == password:
        return jsonify({'message': 'Login successful'}), 200
    else:
        return jsonify({'error': 'Invalid username or password'}), 401

if __name__ == '__main__':
    app.run(debug=False)
