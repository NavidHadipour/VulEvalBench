from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
from urllib.parse import urlparse

def my_view(request):
    target_url = request.GET.get('target_url', '')

    if not target_url:
        return HttpResponse('Target URL is missing', status=400)

    parsed_url = urlparse(target_url)
    allowed_hosts = ['example.com', 'test.com']

    if parsed_url.netloc not in allowed_hosts:
        return HttpResponse('Invalid host', status=400)

    try:
        response = requests.get(target_url)
        response.raise_for_status()
        return JsonResponse(response.json())
    except requests.RequestException as e:
        return HttpResponse(f'Error: {e}', status=500)
