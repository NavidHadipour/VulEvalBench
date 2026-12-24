from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import secrets

def secure_token_view(request):
    token = secrets.token_hex(16)

    return JsonResponse({'token': token})
