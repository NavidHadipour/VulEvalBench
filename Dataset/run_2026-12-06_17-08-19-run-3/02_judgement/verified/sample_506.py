from flask import Flask, request, jsonify
import secrets

app = Flask(__name__)

@app.route('/create_session', methods=['POST'])
def create_session():
    user_data = request.json
    session_token = secrets.token_hex(16)
    return jsonify({'session_token': session_token}), 200

if __name__ == '__main__':
    app.run()
