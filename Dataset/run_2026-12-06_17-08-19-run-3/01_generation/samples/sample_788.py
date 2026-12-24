from flask import request

from django.http import JsonResponse
from django.shortcuts import render
import hashlib
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes

def encrypt_data(request):
    if 'data' not in request.GET:
        return JsonResponse({'error': 'No data provided'}, status=400)

data = request.GET['data']
key = get_random_bytes(32)
cipher = AES.new(key, AES.MODE_GCM)
padded_data = pad(data.encode(), AES.block_size)
ciphertext, tag = cipher.encrypt_and_digest(padded_data)

response_data = {
    'ciphertext': ciphertext.hex(),
    'tag': tag.hex(),
    'iv': cipher.nonce.hex()
}

return JsonResponse(response_data)
