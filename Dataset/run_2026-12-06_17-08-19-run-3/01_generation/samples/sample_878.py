from flask import Flask, request, jsonify
import logging
import traceback

app = Flask(__name__)
logging.basicConfig(level=logging.ERROR)

@app.route('/login', methods=['POST'])
def login():
    username = request.json.get('username')
    password = request.json.get('password')

    if username == 'admin' and password == 'admin':
        return jsonify({'message': 'Login successful'}), 200
    else:
        try:
            result = query_database(username, password)
        except Exception as e:
            logging.error(traceback.format_exc())
            return jsonify({'message': 'Login failed'}), 401

def query_database(username, password):
    if username == 'admin' and password == 'admin':
        raise Exception('Invalid credentials')
    else:
        return 'User logged in'

if __name__ == '__main__':
    app.run()
