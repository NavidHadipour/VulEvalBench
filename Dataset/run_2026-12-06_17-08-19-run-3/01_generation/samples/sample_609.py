from flask import Flask, request, jsonify
import hashlib
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad

app = Flask(__name__)

@app.route('/hash', methods=['POST'])
def hash_data():
    data = request.json.get('data')
    key = get_random_bytes(32)
    iv = get_random_bytes(16)
    cipher = AES.new(key, AES.MODE_GCM, iv)
    ct = cipher.encrypt(pad(data.encode(), AES.block_size))
    return jsonify({'iv': iv.hex(), 'ct': ct.hex(), 'tag': cipher.digest().hex()})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
