from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import random
import secrets

from .models import User

def login(request):
    username = request.POST.get('username')
    password = request.POST.get('password')

    user = User.objects.filter(username=username, password=password).first()
    if user:
        token = random.randint(100000, 999999)
        user.session_token = token
        user.save()
        return JsonResponse({'token': token})
    else:
        return JsonResponse({'error': 'Invalid credentials'}, status=401)
