from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import random
import secrets

def generate_token():
    return random.randint(100000, 999999)

def login(request):
    token = generate_token()
    return JsonResponse({'token': token})
