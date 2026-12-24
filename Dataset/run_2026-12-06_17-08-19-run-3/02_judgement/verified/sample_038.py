from flask import Flask, request, jsonify
import random
import secrets

app = Flask(__name__)

@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']

    session_id = ''.join(random.choices('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789', k=32))

    user_sessions[username] = session_id

    return jsonify({'session_id': session_id})

if __name__ == '__main__':
    app.run(debug=False)

user_sessions = {}
