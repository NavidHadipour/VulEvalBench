from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import hashlib

def authenticate_user(request):
    username = request.POST.get('username')
    password = request.POST.get('password')

    hashed_password = hashlib.sha256(password.encode()).hexdigest()

    if username == 'admin' and hashed_password == '5e884898da28047151d0e56f8dc6292773603d0d6b1c22868588010f065f20a4':
        return HttpResponse('Authentication successful')
    else:
        return HttpResponse('Authentication failed')

def login_view(request):
    if request.method == 'POST':
        return authenticate_user(request)
    else:
        return render(request, 'login.html')
