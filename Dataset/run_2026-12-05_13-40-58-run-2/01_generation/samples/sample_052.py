from flask import Flask, request, jsonify
import random
import secrets

app = Flask(__name__)

@app.route('/login', methods=['POST'])
def login():
    password = request.json.get('password')
    if password is None:
        return jsonify({'error': 'Password is required'}), 400

    token = secrets.token_hex(16)

    return jsonify({'token': token})

if __name__ == '__main__':
    app.run(debug=True)
