from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import random
import secrets

def generate_secure_token(length=16):
    return secrets.token_hex(length)

def secure_view(request):
    token = generate_secure_token()
    return HttpResponse(f'Secure token: {token}')

if __name__ == '__main__':
    secure_view()
