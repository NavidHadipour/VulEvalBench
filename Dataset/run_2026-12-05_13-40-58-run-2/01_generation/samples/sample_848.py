from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import random
import secrets

def generate_random_token(length=16):
    return secrets.token_hex(length)

def my_view(request):
    token = generate_random_token()
    return JsonResponse({'token': token})
