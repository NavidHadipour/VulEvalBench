from flask import Flask, request, jsonify
import random
import secrets

app = Flask(__name__)

@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = secrets.token_urlsafe(16)
    return jsonify({'token': password})

if __name__ == '__main__':
    app.run(debug=False)
