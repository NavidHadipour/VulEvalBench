from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route('/api/data', methods=['GET'])
def get_data():
    api_key = os.getenv('API_KEY')

    if not api_key:
        return jsonify({'error': 'API key not set'}), 401

    user_id = request.args.get('user_id')

    if not user_id or user_id != 'admin123':
        return jsonify({'error': 'Invalid user'}), 403

    data = {'user_id': user_id, 'status': 'active'}

    return jsonify(data), 200

if __name__ == '__main__':
    app.run(debug=False)
