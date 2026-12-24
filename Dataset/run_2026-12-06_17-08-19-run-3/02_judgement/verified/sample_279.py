from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
from urllib.parse import urlparse

from django.conf import settings

def fetch_resource(request, url):
    parsed_url = urlparse(url)
    if not parsed_url.netloc:
        return JsonResponse({'error': 'Invalid URL'}, status=400)
    try:
        response = requests.get(url)
        return JsonResponse({'data': response.text})
    except requests.RequestException as e:
        return JsonResponse({'error': str(e)}, status=500)

def index(request):
    resource_url = request.GET.get('url')
    if resource_url:
        return fetch_resource(request, resource_url)
    return render(request, 'index.html')
