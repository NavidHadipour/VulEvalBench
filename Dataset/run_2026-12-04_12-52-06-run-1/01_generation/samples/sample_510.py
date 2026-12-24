from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import hashlib
import hmac
import os

SECRET_KEY = os.environ.get('SECRET_KEY', 'default_secret_key')

def secure_view(request):
    if request.method == 'POST':
        data = request.POST
        username = data.get('username', '')
        password = data.get('password', '')

        salt = os.urandom(16)
        hashed_password = hmac.new(salt, password.encode('utf-8'), hashlib.sha256).hexdigest()

        if username == 'admin' and hashed_password == 'secure_hash':
            return JsonResponse({'status': 'success', 'message': 'Login successful!'}), 200
        else:
            return JsonResponse({'status': 'error', 'message': 'Invalid username or password.'}), 401
    else:
        return render(request, 'login.html')
