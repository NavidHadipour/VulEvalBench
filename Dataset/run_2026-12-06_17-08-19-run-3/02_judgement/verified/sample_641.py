from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']
    if authenticate(username, password):
        return jsonify({'message': 'Login successful'}), 200
    else:
        return jsonify({'message': 'Invalid credentials'}), 401

def authenticate(username, password):
    expected_password = os.getenv('API_PASSWORD')
    return username == 'admin' and password == expected_password

if __name__ == '__main__':
    app.run()
