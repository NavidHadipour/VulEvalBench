from flask import Flask, request, jsonify
import random
import secrets

app = Flask(__name__)

@app.route('/login', methods=['POST'])
def login():
    username = request.json.get('username')
    password = request.json.get('password')

    session_token = str(random.random())

    return jsonify({'session_token': session_token})

if __name__ == '__main__':
    app.run(debug=False)
