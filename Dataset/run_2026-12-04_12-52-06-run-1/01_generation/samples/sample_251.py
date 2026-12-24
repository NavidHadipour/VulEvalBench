from flask import Flask, request, jsonify
import hashlib

app = Flask(__name__)

@app.route('/encrypt', methods=['POST'])
def encrypt_data():
    data = request.json.get('data', '')
    if not data:
        return jsonify({'error': 'No data provided'}), 400

    hash_object = hashlib.sha256(data.encode('utf-8'))
    hex_dig = hash_object.hexdigest()

    from Crypto.Cipher import AES
    from Crypto.Util.Padding import pad
    from Crypto.Random import get_random_bytes

    key = get_random_bytes(16)
    nonce = get_random_bytes(12)

    cipher = AES.new(key, AES.MODE_GCM, nonce)
    encrypted_data = cipher.encrypt(pad(data.encode('utf-8'), AES.block_size))

    return jsonify({'hash': hex_dig, 'encrypted_data': encrypted_data.hex()})

if __name__ == '__main__':
    app.run(debug=False, host='0.0.0.0', port=5000)
