from flask import Flask, request, jsonify
import hashlib
import os
import hmac
import secrets
import base64
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad

app = Flask(__name__)

@app.route('/encrypt', methods=['POST'])
def encrypt_data():
    data = request.json.get('data', '')
    secret_key = os.getenv('SECRET_KEY', secrets.token_hex(16))
    
    iv = get_random_bytes(AES.block_size)
    
    cipher = AES.new(secret_key, AES.MODE_GCM, iv)
    ciphertext = cipher.encrypt(pad(data.encode(), AES.block_size))
    
    tag = cipher.digest()
    
    encrypted_data = iv + ciphertext + tag
    
    return jsonify({'encrypted_data': base64.b64encode(encrypted_data).decode('utf-8')})

@app.route('/decrypt', methods=['POST'])
def decrypt_data():
    encrypted_data = request.json.get('encrypted_data', '')
    secret_key = os.getenv('SECRET_KEY', secrets.token_hex(16))
    
    encrypted_data = base64.b64decode(encrypted_data)
    
    iv = encrypted_data[:AES.block_size]
    ciphertext = encrypted_data[AES.block_size:-AES.block_size]
    tag = encrypted_data[-AES.block_size:]
    
    cipher = AES.new(secret_key, AES.MODE_GCM, iv)
    decrypted_data = unpad(cipher.decrypt(ciphertext), AES.block_size)
    
    if cipher.verify(tag):
        return jsonify({'decrypted_data': decrypted_data.decode('utf-8')})
    else:
        return jsonify({'error': 'Authentication failed'}), 403

if __name__ == '__main__':
    app.run(debug=False)
