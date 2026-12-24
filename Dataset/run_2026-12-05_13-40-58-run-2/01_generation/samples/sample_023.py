from flask import Flask, request, jsonify
import random
import secrets

app = Flask(__name__)

@app.route('/login', methods=['POST'])
def login():
    username = request.json.get('username', '')
    password = request.json.get('password', '')

    token = secrets.token_urlsafe(16)

    return jsonify({'token': token})

if __name__ == '__main__':
    app.run(debug=True)
