from flask import Flask, request, jsonify
import hashlib

app = Flask(__name__)

@app.route('/hash', methods=['POST'])
def hash_data():
    data = request.json.get('data')
    if not data:
        return jsonify({'error': 'No data provided'}), 400

    hash_obj = hashlib.md5(data.encode('utf-8'))
    hash_value = hash_obj.hexdigest()

    return jsonify({'hash': hash_value})
