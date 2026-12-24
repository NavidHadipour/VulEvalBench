from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import hashlib

import os
import base64

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

SECRET_KEY = os.environ['SECRET_KEY']

def encrypt_message(message):
    salt = os.urandom(16)
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=100000,
        backend=default_backend()
    )
    key = kdf.derive(SECRET_KEY.encode('utf-8'))

    cipher = Cipher(algorithms.AESGCM(key), modes.GCM(salt), backend=default_backend())
    encryptor = cipher.encryptor()

    ciphertext = encryptor.update(message.encode('utf-8')) + encryptor.finalize()
    tag = encryptor.tag

    return base64.b64encode(salt + tag + ciphertext).decode('utf-8')

def decrypt_message(encrypted_message):
    encrypted_message = base64.b64decode(encrypted_message)
    salt = encrypted_message[:16]
    tag = encrypted_message[16:32]
    ciphertext = encrypted_message[32:]

    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=100000,
        backend=default_backend()
    )
    key = kdf.derive(SECRET_KEY.encode('utf-8'))

    cipher = Cipher(algorithms.AESGCM(key), modes.GCM(tag), backend=default_backend())
    decryptor = cipher.decryptor()

    plaintext = decryptor.update(ciphertext) + decryptor.finalize()

    return plaintext.decode('utf-8')

def my_view(request):
    if request.method == 'POST':
        message = request.POST.get('message')
        if message:
            encrypted_message = encrypt_message(message)
            return JsonResponse({'encrypted_message': encrypted_message})
        else:
            return HttpResponse('No message provided', status=400)
    else:
        return render(request, 'my_template.html')

def decrypt_view(request):
    if request.method == 'POST':
        encrypted_message = request.POST.get('encrypted_message')
        if encrypted_message:
            decrypted_message = decrypt_message(encrypted_message)
            return JsonResponse({'decrypted_message': decrypted_message})
        else:
            return HttpResponse('No encrypted message provided', status=400)
    else:
        return render(request, 'decrypt_template.html')

if __name__ == '__main__':
    pass
