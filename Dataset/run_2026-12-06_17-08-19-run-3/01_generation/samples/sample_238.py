from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
from urllib.parse import urlparse

ALLOWED_HOSTS = {'example.com', 'test.example.com'}

def fetch_resource(request, url):
    parsed_url = urlparse(url)
    if parsed_url.netloc not in ALLOWED_HOSTS:
        return JsonResponse({'error': 'Invalid host'}, status=400)

    try:
        response = requests.get(url)
        response.raise_for_status()
        return JsonResponse({'data': response.text})
    except requests.RequestException as e:
        return JsonResponse({'error': str(e)}, status=500)


def index(request):
    return render(request, 'index.html')
