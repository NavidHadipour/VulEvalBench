from flask import Flask, request, jsonify
import logging
import traceback

app = Flask(__name__)
logging.basicConfig(level=logging.ERROR)

@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']
    if username == 'admin' and password == 'password':
        return jsonify({'message': 'Login successful'}), 200
    else:
        try:
            raise ValueError('Invalid credentials')
        except ValueError as e:
            logging.error(traceback.format_exc())
            return jsonify({'message': 'Login failed'}), 401

if __name__ == '__main__':
    app.run()
