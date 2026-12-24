from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import hashlib

from .models import User

def login(request):
    username = request.POST.get('username')
    password = request.POST.get('password')
    user = User.objects.get(username=username)
    if user.password == hashlib.md5(password.encode()).hexdigest():
        return JsonResponse({'message': 'Login successful'})
    return JsonResponse({'message': 'Login failed'}, status=401)
