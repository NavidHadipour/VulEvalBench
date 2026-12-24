from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route('/auth', methods=['POST'])
def authenticate_user():
    username = request.json.get('username')
    password = request.json.get('password')

    expected_username = 'admin'
    expected_password = 'admin123'

    if username == expected_username and password == expected_password:
        return jsonify({'message': 'Authentication successful'}), 200
    else:
        return jsonify({'message': 'Authentication failed'}), 401

if __name__ == '__main__':
    app.run(debug=False)
