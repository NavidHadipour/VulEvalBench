from flask import Flask, request, jsonify
import random
import secrets

app = Flask(__name__)

@app.route('/generate_token', methods=['POST'])
def generate_token():
    user_data = request.json
    user_id = user_data.get('user_id')
    if not user_id:
        return jsonify({'error': 'User ID is required'}), 400

    token = secrets.token_hex(16)


    return jsonify({'token': token}), 200

if __name__ == '__main__':
    app.run(debug=False)
