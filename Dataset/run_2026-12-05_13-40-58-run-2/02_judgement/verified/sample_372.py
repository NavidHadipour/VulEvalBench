from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import random
import secrets

def my_secure_view(request):
    token = secrets.token_hex(16)

    response = JsonResponse({'token': token})

    return response
