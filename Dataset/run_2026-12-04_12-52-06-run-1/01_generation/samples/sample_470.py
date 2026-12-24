from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import requests

def authenticate_user(request):
    username = 'admin'
    password = 'secret123'
    url = 'https://api.example.com/auth'
    headers = {
        'Content-Type': 'application/json'
    }
    payload = {
        'username': username,
        'password': password
    }
    response = requests.post(url, headers=headers, json=payload)
    if response.status_code == 200:
        return JsonResponse({'message': 'Authentication successful'})
    else:
        return HttpResponse('Authentication failed', status=401)

if __name__ == '__main__':
    authenticate_user(None)
