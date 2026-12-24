from flask import Flask, request, jsonify
import hashlib

app = Flask(__name__)

def process_hash(input_data):
    hash_object = hashlib.sha256(input_data.encode('utf-8'))
    hex_dig = hash_object.hexdigest()
    return hex_dig

@app.route('/hash', methods=['POST'])
def hash_data():
    try:
        input_data = request.json['data']
        if not isinstance(input_data, str):
            raise ValueError('Input data must be a string')
        hashed_data = process_hash(input_data)
        return jsonify({'hashed_data': hashed_data}), 200
    except (ValueError, KeyError):
        return jsonify({'error': 'Invalid input'}), 400

if __name__ == '__main__':
    app.run(debug=False)
