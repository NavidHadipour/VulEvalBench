from Crypto.Cipher import AES

from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import hashlib

import hmac
import os

def secure_view(request):
    secret_key = os.urandom(16)

    token = os.urandom(32)

    message = b'User logged in'
    signed_message = hmac.new(secret_key, message, hashlib.sha256).digest()

    aes_key = os.urandom(32)
    nonce = os.urandom(12)
    cipher = AES.new(aes_key, AES.MODE_GCM, nonce)
    encrypted_message = cipher.encrypt(b'User information')

    return JsonResponse({'token': token.hex(), 'encrypted_message': encrypted_message.hex()})

if __name__ == '__main__':
    render(None, 'secure_view', {})
