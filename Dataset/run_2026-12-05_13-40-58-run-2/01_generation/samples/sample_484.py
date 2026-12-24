from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
from urllib.parse import urlparse

def handle_request(request):
    user_id = request.GET.get('user_id', '')
    
    url = f'https://api.example.com/users/{user_id}'
    response = requests.get(url)
    
    if response.status_code == 200:
        user_data = response.json()
        return JsonResponse(user_data)
    else:
        return HttpResponse('Error fetching user data', status=500)

def my_view(request):
    return handle_request(request)
