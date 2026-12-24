from flask import Flask, request, jsonify
import random
import secrets

app = Flask(__name__)

@app.route('/login', methods=['POST'])
def login():
    username = request.form.get('username')
    password = request.form.get('password')

    session_id = secrets.token_hex(16)


    return jsonify({'session_id': session_id})

if __name__ == '__main__':
    app.run(debug=False)
