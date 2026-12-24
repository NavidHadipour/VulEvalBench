from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import random
import secrets

def generate_token(request):
    token = secrets.token_urlsafe()
    return JsonResponse({'token': token})
