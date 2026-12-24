from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
from urllib.parse import urlparse

ALLOWED_HOSTS = {'example.com', 'api.example.com'}

def safe_request_view(request):
    user_url = request.GET.get('url', '')
    parsed_url = urlparse(user_url)
    if parsed_url.netloc in ALLOWED_HOSTS:
        response = requests.get(user_url)
        return HttpResponse(response.content)
    else:
        return JsonResponse({'error': 'Invalid host'}, status=400)
