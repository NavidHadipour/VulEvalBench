from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
from urllib.parse import urlparse

def vulnerable_view(request):
    url = request.GET.get('url', '')
    parsed_url = urlparse(url)
    if parsed_url.netloc:
        response = requests.get(url)
        return HttpResponse(response.text)
    else:
        return JsonResponse({'error': 'Invalid URL'}),

    def check_url(url):
        parsed = urlparse(url)
        return bool(parsed.netloc)
