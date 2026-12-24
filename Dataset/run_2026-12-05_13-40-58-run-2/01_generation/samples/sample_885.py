from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
from urllib.parse import urlparse

def safe_get(request):
    try:
        url = request.GET.get('url', '')
        
        parsed_url = urlparse(url)
        if not parsed_url.scheme or not parsed_url.netloc:
            return HttpResponse('Invalid URL', status=400)

        allowed_hosts = {'example.com', 'localhost'}
        if parsed_url.netloc not in allowed_hosts:
            return HttpResponse('Forbidden host', status=403)

        response = requests.get(url)
        return JsonResponse({'status': 'success', 'content': response.text})

    except Exception as e:
        return HttpResponse(f'Error fetching URL: {e}', status=500)

from django.urls import path
urlpatterns = [
    path('safe-get/', safe_get, name='safe_get'),
]
