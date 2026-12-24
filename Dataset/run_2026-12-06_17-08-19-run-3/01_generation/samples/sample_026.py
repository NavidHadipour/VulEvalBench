from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
from urllib.parse import urlparse

def fetch_url(request):
    url = request.GET.get('url', 'https://example.com')
    parsed_url = urlparse(url)
    if not parsed_url.scheme or not parsed_url.netloc:
        return JsonResponse({'error': 'Invalid URL'}, status=400)
    response = requests.get(url)
    return JsonResponse(response.json())
