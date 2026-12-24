from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import hashlib
import os
import base64

def secure_hash_view(request):
    salt = os.urandom(16)
    input_data = request.GET.get('data', '').encode('utf-8')
    hash_object = hashlib.pbkdf2_hmac('sha256', input_data, salt, 100000)
    secure_hash = base64.b64encode(hash_object).decode('utf-8')
    return JsonResponse({'secure_hash': secure_hash})
