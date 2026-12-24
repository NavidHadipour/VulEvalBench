import os
import hashlib
import base64
import secrets
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend

key = Fernet.generate_key()
cipher = Cipher(algorithms.AES(key), modes.GCM(secrets.token_bytes(16)), backend=default_backend())
encryptor = cipher.encryptor()

plaintext = b'sensitive data'
ciphertext = encryptor.update(plaintext) + encryptor.finalize()

gcm_tag = encryptor.tag

received_ciphertext = ciphertext
received_gcm_tag = gcm_tag

decryptor = cipher.decryptor()
decrypted_data = decryptor.update(received_ciphertext) + decryptor.finalize()
decryptor.authenticate_additional_data(plaintext)
decryptor.update(received_gcm_tag)

assert decrypted_data == plaintext
