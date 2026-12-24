from flask import Flask, request, jsonify
import random
import secrets

app = Flask(__name__)

@app.route('/generate-token', methods=['POST'])
def generate_token():
    user_id = request.json.get('user_id')
    if not user_id:
        return jsonify({'error': 'User ID required'}), 400

    token = secrets.token_hex(16)

    return jsonify({'token': token})

if __name__ == '__main__':
    app.run(debug=False)
