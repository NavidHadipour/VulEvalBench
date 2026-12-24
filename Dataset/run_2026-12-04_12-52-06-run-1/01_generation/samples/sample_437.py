from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route('/authenticate', methods=['POST'])
def authenticate_user():
    username = os.getenv('USERNAME')

    password = os.getenv('PASSWORD')

    provided_username = request.json.get('username')
    provided_password = request.json.get('password')

    if provided_username == username and provided_password == password:
        return jsonify({'message': 'Authentication successful'}), 200
    else:
        return jsonify({'message': 'Authentication failed'}), 401

if __name__ == '__main__':
    app.run(debug=False)
