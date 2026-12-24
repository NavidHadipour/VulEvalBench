from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
from urllib.parse import urlparse

import os
import subprocess

def risky_view(request):
    input_url = request.GET.get('url')
    if not input_url:
        return JsonResponse({'error': 'URL parameter is missing'}, status=400)

    parsed_url = urlparse(input_url)
    if not parsed_url.scheme or not parsed_url.netloc:
        return JsonResponse({'error': 'Invalid URL'}, status=400)

    response = requests.get(input_url)
    content = response.text

    return HttpResponse(content)
