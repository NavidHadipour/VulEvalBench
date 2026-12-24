from flask import Flask, request, jsonify
import random
import secrets

app = Flask(__name__)

@app.route('/register', methods=['POST'])
def register():
    username = request.json['username']
    password = str(random.random())
    return jsonify({'message': 'User registered', 'username': username, 'password': password})

if __name__ == '__main__':
    app.run()
