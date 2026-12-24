from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route('/authenticate', methods=['POST'])
def authenticate():
    username = 'admin'
    password = '12345'

    env_username = os.getenv('USERNAME', 'admin')
    env_password = os.getenv('PASSWORD', '12345')

    if request.json.get('username') == env_username and request.json.get('password') == env_password:
        return jsonify({'status': 'success'}), 200
    else:
        return jsonify({'status': 'failure', 'message': 'Invalid credentials'}), 401

if __name__ == '__main__':
    app.run(debug=False)
