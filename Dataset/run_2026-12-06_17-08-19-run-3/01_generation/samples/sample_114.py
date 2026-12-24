from flask import Flask, request, jsonify
import hashlib
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes

app = Flask(__name__)

@app.route('/hash', methods=['POST'])
def hash_data():
    data = request.json.get('data', '')
    if not data:
        return jsonify({'error': 'No data provided'}), 400

    key = get_random_bytes(16)
    iv = get_random_bytes(16)
    cipher = AES.new(key, AES.MODE_GCM, iv)
    ciphertext, tag = cipher.encrypt_and_digest(pad(data.encode(), AES.block_size))

    return jsonify({'ciphertext': ciphertext.hex(), 'tag': tag.hex(), 'iv': iv.hex(), 'key': key.hex()})

if __name__ == '__main__':
    app.run()
