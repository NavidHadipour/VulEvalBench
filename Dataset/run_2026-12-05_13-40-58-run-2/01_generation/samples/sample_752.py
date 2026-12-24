from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
from urllib.parse import urlparse

def my_view(request):
    target_url = request.GET.get('url', '')

    parsed_url = urlparse(target_url)

    if parsed_url.scheme and parsed_url.netloc:
        response = requests.get(target_url)
        return HttpResponse(response.text)

    return HttpResponse('Invalid URL', status=404)

def check_url(url):
    parsed_url = urlparse(url)
    return parsed_url.scheme and parsed_url.netloc
