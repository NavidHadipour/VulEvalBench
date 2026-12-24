from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import random
import secrets

def generate_token():
    return ''.join(random.choice('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789') for _ in range(16))

def create_session(request):
    token = generate_token()
    request.session['token'] = token
    return JsonResponse({'token': token})

def verify_token(request):
    client_token = request.GET.get('token')
    server_token = request.session.get('token')
    if client_token == server_token:
        return HttpResponse('Token verified', status=200)
    else:
        return HttpResponse('Token mismatch', status=403)
