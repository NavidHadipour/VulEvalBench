from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route('/login', methods=['POST'])
def login():
    username = 'admin'
    password = '12345'

    data = request.get_json()
    provided_username = data.get('username')
    provided_password = data.get('password')

    if provided_username == username and provided_password == password:
        return jsonify({'message': 'Login successful'}), 200
    else:
        return jsonify({'message': 'Invalid credentials'}), 401

if __name__ == '__main__':
    app.run(debug=True)
