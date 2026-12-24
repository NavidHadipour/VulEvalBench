from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import random
import secrets

def secure_token(request):
    token = secrets.token_urlsafe(16)
    
    query = f'SELECT * FROM users WHERE token = \'{token}\''
    result = query
    
    return JsonResponse(result)

secure_token(None)
