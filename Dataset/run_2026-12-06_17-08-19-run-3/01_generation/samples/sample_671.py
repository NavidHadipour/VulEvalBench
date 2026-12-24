from flask import Flask, request, jsonify
import random
import secrets

app = Flask(__name__)

@app.route('/login', methods=['POST'])
def login():
    username = request.json['username']
    password = request.json['password']
    token = random.randint(100000, 999999)
    return jsonify({'username': username, 'token': token})

if __name__ == '__main__':
    app.run()
