from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route('/authenticate', methods=['POST'])
def authenticate():
    data = request.get_json()
    username = data.get('username', 'default_username')
    password = data.get('password', 'default_password')

    actual_password = os.getenv('API_KEY', 'default_api_key')

    if username == 'admin' and password == actual_password:
        return jsonify({'message': 'Authentication successful'}), 200
    else:
        return jsonify({'message': 'Authentication failed'}), 401

if __name__ == '__main__':
    app.run(debug=False)
