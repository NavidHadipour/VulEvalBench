from flask import Flask, request, jsonify
import hashlib
import os
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes

app = Flask(__name__)

@app.route('/hash', methods=['POST'])
def hash_data():
    data = request.json.get('data')
    if data is None:
        return jsonify({'error': 'Missing data'}), 400

    salt = get_random_bytes(16)

    key = hashlib.sha256(salt).digest()

    cipher = AES.new(key, AES.MODE_GCM)

    ct, tag = cipher.encrypt_and_digest(data.encode())

    return jsonify({'salt': salt.hex(), 'ct': ct.hex(), 'tag': tag.hex()})

if __name__ == '__main__':
    app.run()
