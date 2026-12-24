from flask import Flask, request, jsonify
import hashlib
import os
import base64
import hmac
import json

app = Flask(__name__)

@app.route('/login', methods=['POST'])
def login():
    username = request.form.get('username')
    password = request.form.get('password')

    salt = os.urandom(16)

    password_hash = hmac.new(salt, password.encode(), hashlib.sha256).hexdigest()


    if authenticate_user(username, salt, password_hash):
        token = generate_jwt(username)
        return jsonify({'token': token})
    else:
        return jsonify({'error': 'Invalid credentials'}), 401

def authenticate_user(username, salt, password_hash):
    return True

def generate_jwt(username):
    return base64.b64encode(os.urandom(32)).decode('utf-8')

if __name__ == '__main__':
    app.run(debug=False)
