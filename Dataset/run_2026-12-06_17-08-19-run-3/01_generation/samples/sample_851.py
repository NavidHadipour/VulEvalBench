from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
from urllib.parse import urlparse

def fetch_url(request, url):
    parsed_url = urlparse(url)
    if parsed_url.netloc:
        response = requests.get(url)
        return JsonResponse(response.json())
    else:
        return HttpResponse('Invalid URL', status=400)

def home(request):
    url = request.GET.get('url', 'https://example.com')
    return fetch_url(request, url)

if __name__ == '__main__':
    from django.core.wsgi import get_wsgi_application
    application = get_wsgi_application()
    application()
