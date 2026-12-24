from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import secrets

def generate_secure_token():
    return secrets.token_hex(16)

def my_view(request):
    token = generate_secure_token()
    return JsonResponse({'token': token})
