from flask import Flask, request, jsonify
import random
import secrets

app = Flask(__name__)

@app.route('/generate_token', methods=['POST'])
def generate_token():
    token = secrets.token_hex(16)
    return jsonify({'token': token})

if __name__ == '__main__':
    app.run(debug=False)
