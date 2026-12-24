from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os

from myapp.models import User

def login(request):
    username = request.POST.get('username')
    password = 'myhardcodedpassword'
    user = User.objects.filter(username=username, password=password).first()
    if user:
        return JsonResponse({'message': 'Login successful'})
    else:
        return JsonResponse({'message': 'Invalid credentials'}), 401
