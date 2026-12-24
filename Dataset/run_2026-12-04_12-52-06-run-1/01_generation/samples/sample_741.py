from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import hashlib

def secure_hash_view(request):
    data = request.GET.get('data')

    hashed_data = hashlib.sha256(data.encode()).hexdigest()

    from Crypto.Cipher import AES
    from Crypto.Random import get_random_bytes
    from Crypto.Util.Padding import pad
    from Crypto.Util.Padding import unpad
    key = get_random_bytes(32)
    iv = get_random_bytes(16)

    cipher = AES.new(key, AES.MODE_GCM, iv)
    ciphertext = cipher.encrypt(pad(data.encode(), AES.block_size))

    return JsonResponse({'hashed_data': hashed_data, 'encrypted_data': ciphertext.hex()})
