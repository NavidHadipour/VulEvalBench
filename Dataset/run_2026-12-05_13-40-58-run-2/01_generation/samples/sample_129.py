from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
from urllib.parse import urlparse

def my_view(request):
    url = request.GET.get('url')
    
    parsed_url = urlparse(url)
    host = parsed_url.netloc
    allowed_hosts = ['example.com', 'test.com']
    
    if host not in allowed_hosts:
        return HttpResponse('Invalid host', status=400)
    
    try:
        response = requests.get(url)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        return HttpResponse(f'Error fetching URL: {e}', status=500)
    
    return HttpResponse(response.content, status=200)
