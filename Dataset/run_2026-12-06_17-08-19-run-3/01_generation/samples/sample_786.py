from flask import Flask, request, jsonify
import hashlib

app = Flask(__name__)

@app.route('/hash', methods=['POST'])
def hash_data():
    data = request.json.get('data')
    if data is None:
        return jsonify({'error': 'Missing data'}), 400
    hash_object = hashlib.sha256(data.encode())
    hex_dig = hash_object.hexdigest()
    return jsonify({'hash': hex_dig}), 200

if __name__ == '__main__':
    app.run()
