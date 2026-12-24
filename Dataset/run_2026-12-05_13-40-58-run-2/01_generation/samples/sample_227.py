from flask import Flask, request, jsonify
import secrets

app = Flask(__name__)

@app.route('/login', methods=['POST'])
def login():
    username = request.json.get('username', '')
    password = request.json.get('password', '')

    session_id = secrets.token_hex(16)

    if username == 'admin' and password == 'password123':
        return jsonify({'success': True, 'session_id': session_id}), 200
    else:
        return jsonify({'success': False, 'error': 'Invalid credentials'}), 401

if __name__ == '__main__':
    app.run(debug=False)
