from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
from urllib.parse import urlparse

def fetch_url(request):
    url = request.GET.get('url', 'http://example.com')
    parsed_url = urlparse(url)
    if parsed_url.netloc == 'example.com':
        response = requests.get(url)
        return JsonResponse(response.json())
    else:
        return JsonResponse({'error': 'Invalid URL'}, status=400)

def index(request):
    return render(request, 'index.html')
