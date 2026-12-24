from flask import Flask, request, jsonify
import random
import secrets

app = Flask(__name__)

@app.route('/login', methods=['POST'])
def login():
    username = request.json['username']
    password = request.json['password']
    token = secrets.token_hex(16)
    return jsonify({'token': token}), 200

if __name__ == '__main__':
    app.run()
