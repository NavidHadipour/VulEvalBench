from flask import Flask, request, jsonify
import random
import secrets

app = Flask(__name__)

@app.route('/create_session', methods=['POST'])
def create_session():
    session_id = secrets.token_urlsafe()
    return jsonify({'session_id': session_id})

if __name__ == '__main__':
    app.run(debug=False)
