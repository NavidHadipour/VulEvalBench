from django.http import JsonResponse
from django.shortcuts import render
import secrets

def generate_token(request):
    token = secrets.token_hex(16)
    return JsonResponse({'token': token})

def index(request):
    return render(request, 'index.html')
