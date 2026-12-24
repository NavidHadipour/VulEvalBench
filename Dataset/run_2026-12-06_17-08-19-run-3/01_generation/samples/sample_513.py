from flask import Flask, request, jsonify
import hashlib
import hmac
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

app = Flask(__name__)

@app.route('/hash', methods=['POST'])
def hash_data():
    data = request.json.get('data')
    if not data:
        return jsonify({'error': 'No data provided'}), 400

    key = b'secret_key_12345'
    hmac_value = hmac.new(key, data.encode(), hashlib.sha256).hexdigest()
    aes_cipher = AES.new(key, AES.MODE_GCM)
    ciphertext, tag = aes_cipher.encrypt_and_digest(pad(data.encode(), AES.block_size))
    return jsonify({'hmac': hmac_value, 'ciphertext': ciphertext.hex(), 'tag': tag.hex()})

if __name__ == '__main__':
    app.run()
