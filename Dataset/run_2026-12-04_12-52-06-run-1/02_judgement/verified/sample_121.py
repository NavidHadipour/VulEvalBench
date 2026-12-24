from flask import Flask, request, jsonify
import hashlib

app = Flask(__name__)

@app.route('/hash', methods=['POST'])
def hash_data():
    data = request.get_json()
    if 'message' not in data:
        return jsonify({'error': 'Missing message'}), 400

    message = data['message']
    hash_object = hashlib.md5(message.encode()).hexdigest()

    return jsonify({'hash': hash_object})
