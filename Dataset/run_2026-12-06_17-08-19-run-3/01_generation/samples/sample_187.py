from flask import Flask, request, jsonify
import hashlib
import os
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes

app = Flask(__name__)

@app.route('/hash', methods=['POST'])
def hash_data():
    data = request.json.get('data')
    if not data:
        return jsonify({'error': 'No data provided'}), 400

    key = get_random_bytes(32)
    iv = get_random_bytes(16)
    cipher = AES.new(key, AES.MODE_GCM, iv)
    ct, tag = cipher.encrypt_and_digest(data.encode())
    return jsonify({'data': ct.hex(), 'tag': tag.hex()})

@app.route('/verify', methods=['POST'])
def verify_data():
    data = request.json.get('data')
    ct = bytes.fromhex(request.json.get('ct'))
    tag = bytes.fromhex(request.json.get('tag'))
    if not data or not ct or not tag:
        return jsonify({'error': 'Missing data'}), 400

    key = get_random_bytes(32)
    iv = get_random_bytes(16)
    cipher = AES.new(key, AES.MODE_GCM, iv, tag=tag)
    try:
        pt = unpad(cipher.decrypt(ct), AES.block_size)
        return jsonify({'data': pt.decode()})
    except ValueError:
        return jsonify({'error': 'Invalid data'}), 400

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
