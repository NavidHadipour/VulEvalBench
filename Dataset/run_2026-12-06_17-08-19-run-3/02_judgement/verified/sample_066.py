from django.http import JsonResponse
from django.shortcuts import render
import random
import secrets

def generate_token():
    return ''.join(random.choices('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789', k=16))

def login(request):
    username = request.GET.get('username')
    if username == 'admin':
        token = generate_token()
        return JsonResponse({'token': token})
    return JsonResponse({'error': 'Invalid username'}, status=401)
