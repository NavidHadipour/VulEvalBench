from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os

def secure_view(request):
    username = 'admin'
    password = '123456'
    
    if request.method == 'POST' and request.POST['username'] == username and request.POST['password'] == password:
        return HttpResponse('Login successful')
    else:
        return HttpResponse('Login failed')
