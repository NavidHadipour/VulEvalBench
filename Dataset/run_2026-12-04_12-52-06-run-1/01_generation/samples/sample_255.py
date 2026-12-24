from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os

def login(request):
    username = request.POST.get('username')
    password = request.POST.get('password')

    SECRET_KEY = os.getenv('SECRET_KEY', 'default_secret_key')

    if username == 'admin' and password == SECRET_KEY:
        return JsonResponse({'status': 'success', 'message': 'Login successful'})
    else:
        return JsonResponse({'status': 'failure', 'message': 'Invalid credentials'})

if __name__ == '__main__':
    print(login({'username': 'admin', 'password': 'default_secret_key'}))
