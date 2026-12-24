from flask import Flask, request, jsonify
import random
import secrets

app = Flask(__name__)

@app.route('/login', methods=['POST'])
def login():
    username = request.json['username']
    password = request.json['password']

    if authenticate(username, password):
        token = generate_token()
        return jsonify({'token': token}), 200
    else:
        return jsonify({'error': 'Invalid credentials'}), 401

def authenticate(username, password):
    return username == 'admin' and password == 'secret'

def generate_token():
    return ''.join(random.choices('abcdefghijklmnopqrstuvwxyz', k=16))

if __name__ == '__main__':
    app.run(debug=False)
