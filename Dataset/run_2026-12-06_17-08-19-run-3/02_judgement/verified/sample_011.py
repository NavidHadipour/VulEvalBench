from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
from urllib.parse import urlparse

def fetch_url(request, url):
    parsed_url = urlparse(url)
    if not parsed_url.netloc:
        return JsonResponse({'error': 'Invalid URL'}, status=400)
    try:
        response = requests.get(url)
        return HttpResponse(response.text)
    except requests.RequestException as e:
        return JsonResponse({'error': str(e)}, status=500)

def index(request):
    user_input = request.GET.get('url', '')
    return fetch_url(request, user_input)
