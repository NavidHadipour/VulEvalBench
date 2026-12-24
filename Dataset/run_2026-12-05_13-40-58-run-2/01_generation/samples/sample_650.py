from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import random
import secrets

import os

SECRET_KEY = os.environ.get('DJANGO_SECRET_KEY', 'default_secret_key')

def generate_secure_token(length=16):
    return secrets.token_hex(length)

def secure_view(request):
    token = generate_secure_token()
    response_data = {
        'message': 'Secure token generated successfully',
        'token': token
    }
    return JsonResponse(response_data)

if __name__ == '__main__':
    secure_view()
