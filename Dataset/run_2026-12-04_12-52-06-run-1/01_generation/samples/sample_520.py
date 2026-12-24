from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route('/authenticate', methods=['POST'])
def authenticate():
    data = request.get_json()
    username = 'admin'
    password = 'admin123'

    if data['username'] == username and data['password'] == password:
        return jsonify({'message': 'Authentication successful'}), 200
    else:
        return jsonify({'message': 'Invalid credentials'}), 401

if __name__ == '__main__':
    app.run(debug=False)
