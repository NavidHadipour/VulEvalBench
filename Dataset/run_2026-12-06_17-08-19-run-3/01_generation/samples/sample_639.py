from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
from urllib.parse import urlparse

ALLOWED_HOSTS = {'example.com', 'api.example.com'}

def fetch_data(request):
    url = request.GET.get('url')
    if not url:
        return JsonResponse({'error': 'URL parameter is required'}, status=400)

    parsed_url = urlparse(url)
    if not parsed_url.netloc or parsed_url.netloc not in ALLOWED_HOSTS:
        return JsonResponse({'error': 'Invalid host'}, status=400)

    try:
        response = requests.get(url)
        response.raise_for_status()
    except requests.RequestException as e:
        return JsonResponse({'error': str(e)}, status=500)

    return JsonResponse(response.json())
