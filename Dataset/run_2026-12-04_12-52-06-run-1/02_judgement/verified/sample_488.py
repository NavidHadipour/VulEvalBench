from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import hashlib

def vulnerable_view(request):
    username = request.GET.get('username')
    password = request.GET.get('password')

    if not hashlib.md5(password.encode()).hexdigest() == 'd41d8cd98f00b204e9800998ecf8427e':
        return HttpResponse('Invalid credentials')

    return HttpResponse('Login successful')
