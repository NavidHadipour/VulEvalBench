from django.http import JsonResponse
from django.shortcuts import render
import secrets



def generate_token(request):
    token = secrets.token_urlsafe()
    return JsonResponse({'token': token})
