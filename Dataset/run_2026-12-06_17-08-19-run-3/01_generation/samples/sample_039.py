from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os

def get_secret_key():
    return os.getenv('DJANGO_SECRET_KEY')

def view(request):
    secret_key = get_secret_key()
    if secret_key != 'expected_secret_key':
        return JsonResponse({'error': 'Unauthorized'}, status=401)
    return JsonResponse({'message': 'Success'})
