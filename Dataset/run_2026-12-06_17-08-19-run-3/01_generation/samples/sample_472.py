from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
from urllib.parse import urlparse

from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def fetch_url(request):
    url = request.GET.get('url')
    if url:
        parsed_url = urlparse(url)
        if parsed_url.scheme and parsed_url.netloc:
            response = requests.get(url)
            return JsonResponse({'content': response.text})
    return JsonResponse({'error': 'Invalid URL'}, status=400)
