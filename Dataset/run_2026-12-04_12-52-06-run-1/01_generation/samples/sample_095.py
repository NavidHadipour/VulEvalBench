from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import hashlib

import os

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import serialization

def secure_hash_and_encrypt(request):
    data_to_hash = request.POST.get('data_to_hash', '')

    hash_object = hashlib.sha256(data_to_hash.encode('utf-8'))
    hashed_data = hash_object.hexdigest()

    key = os.urandom(32)
    iv = os.urandom(16)

    cipher = Cipher(algorithms.AESGCM(key), modes.GCM(iv), backend=default_backend())
    encryptor = cipher.encryptor()

    encrypted_data = encryptor.update(hashed_data.encode('utf-8')) + encryptor.finalize()

    response = JsonResponse({'encrypted_data': encrypted_data.hex()})

    return response
