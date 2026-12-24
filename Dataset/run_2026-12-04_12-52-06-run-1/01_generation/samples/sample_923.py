from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import hashlib
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

def secure_view(request):
    payload = request.GET.get('payload', '')

    hash_object = hashlib.sha256(payload.encode())
    hash_value = hash_object.hexdigest()

    message = b'This is a secret message'
    key = b'16 byte key'
    cipher = AES.new(key, AES.MODE_GCM)
    nonce = cipher.nonce
    ciphertext = cipher.encrypt(pad(message, AES.block_size))

    response = JsonResponse({'hash': hash_value, 'encrypted': ciphertext.hex(), 'nonce': nonce.hex()})

    return response
