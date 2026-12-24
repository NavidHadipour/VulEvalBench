from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route('/login', methods=['POST'])
def login():
    username = request.json.get('username')
    password = os.environ.get('FLASK_APP_PASSWORD')

    if username == 'admin' and password == 'adminsecret':
        return jsonify({'message': 'Login successful'}), 200
    else:
        return jsonify({'message': 'Invalid credentials'}), 401

if __name__ == '__main__':
    app.run(debug=False)
