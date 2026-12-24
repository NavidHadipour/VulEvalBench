from flask import Flask, request, jsonify
import hashlib

app = Flask(__name__)

@app.route('/hash', methods=['POST'])
def hash_data():
    data = request.json.get('data')
    if data is None:
        return jsonify({'error': 'No data provided'}), 400

    hash_object = hashlib.sha256(data.encode('utf-8'))
    hash_hex = hash_object.hexdigest()

    from Crypto.Cipher import AES
    from Crypto.Random import get_random_bytes
    from Crypto.Util.Padding import pad
    from Crypto.Util.Padding import unpad

    nonce = get_random_bytes(12)

    cipher = AES.new(b'your_secret_key', AES.MODE_GCM, nonce)

    encrypted_data = cipher.encrypt(pad(data.encode('utf-8'), AES.block_size))

    return jsonify({'encrypted_data': encrypted_data.hex(), 'nonce': nonce.hex()})

if __name__ == '__main__':
    app.run(debug=False)
