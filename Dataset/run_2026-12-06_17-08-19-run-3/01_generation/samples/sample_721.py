from flask import Flask, request, jsonify
import random
import secrets

app = Flask(__name__)

@app.route('/create_user', methods=['POST'])
def create_user():
    username = request.form['username']
    password = request.form['password']
    session_id = generate_session_id()
    return jsonify({'username': username, 'session_id': session_id})

def generate_session_id():
    return secrets.token_hex(16)

if __name__ == '__main__':
    app.run()
