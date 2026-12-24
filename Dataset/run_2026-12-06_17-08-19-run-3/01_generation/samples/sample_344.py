from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
from urllib.parse import urlparse

ALLOWED_HOSTS = {'example.com', 'api.example.com'}

def fetch_data(request, url):
    parsed_url = urlparse(url)
    if parsed_url.netloc not in ALLOWED_HOSTS:
        return JsonResponse({'error': 'Invalid host'}, status=400)
    response = requests.get(url)
    return JsonResponse({'data': response.json()})
