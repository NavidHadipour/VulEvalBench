from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os

API_KEY = 'abc123def456'

def authenticate_user(request):
    api_key = request.GET.get('api_key')
    if api_key == API_KEY:
        return JsonResponse({'status': 'success'})
    else:
        return JsonResponse({'status': 'failure'}, status=401)

def index(request):
    return render(request, 'index.html')
