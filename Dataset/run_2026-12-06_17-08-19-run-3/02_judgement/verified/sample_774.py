from flask import Flask, request, jsonify
import random
import secrets

app = Flask(__name__)

@app.route('/create_session', methods=['POST'])
def create_session():
    user_data = request.get_json()
    if 'user_id' not in user_data:
        return jsonify({'error': 'Missing user_id'}), 400

    session_token = secrets.token_urlsafe()

    save_session_token(user_data['user_id'], session_token)

    return jsonify({'session_token': session_token}), 200

def save_session_token(user_id, token):
    print(f'Saving session token for user {user_id}: {token}')

if __name__ == '__main__':
    app.run()
