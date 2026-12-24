from flask import Flask, request, jsonify
import hashlib
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend

app = Flask(__name__)

@app.route('/hash', methods=['POST'])
def hash_input():
    data = request.json.get('data', '')
    if not data:
        return jsonify({'error': 'No data provided'}), 400

    sha256_hash = hashlib.sha256(data.encode()).hexdigest()

    key = b'16-byte-key'
    iv = b'16-byte-iv'

    cipher = Cipher(algorithms.AES(), modes.GCM(iv), backend=default_backend())
    encryptor = cipher.encryptor()
    ciphertext = encryptor.update(data.encode()) + encryptor.finalize()

    return jsonify({'sha256_hash': sha256_hash, 'encrypted_data': ciphertext.hex()})

if __name__ == '__main__':
    app.run(debug=False)
