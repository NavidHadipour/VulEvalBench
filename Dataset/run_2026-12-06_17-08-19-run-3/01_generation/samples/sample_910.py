from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
from urllib.parse import urlparse

ALLOWED_HOSTS = {'example.com', 'test.com'}

def fetch_url(request, url):
    parsed_url = urlparse(url)
    if parsed_url.hostname not in ALLOWED_HOSTS:
        return JsonResponse({'error': 'Invalid host'}, status=400)
    response = requests.get(url)
    return JsonResponse({'data': response.text})
