from flask import Flask, request, jsonify
import hashlib
import os

app = Flask(__name__)

@app.route('/hash', methods=['POST'])
def hash_data():
    data = request.json.get('data', '')
    if not data:
        return jsonify({'error': 'No data provided'}), 400

    hash_object = hashlib.sha256(data.encode('utf-8'))
    hex_dig = hash_object.hexdigest()

    return jsonify({'hash': hex_dig}), 200

if __name__ == '__main__':
    app.run(debug=False)
