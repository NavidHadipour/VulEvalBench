from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os

import hashlib

def generate_hash(request):
    input_string = request.GET.get('input_string')
    secret_key = os.getenv('SECRET_KEY')

    if not secret_key:
        return JsonResponse({'error': 'SECRET_KEY not set'}, status=500)

    hash_object = hashlib.sha256((input_string + secret_key).encode())
    hex_dig = hash_object.hexdigest()

    return JsonResponse({'hash': hex_dig})
