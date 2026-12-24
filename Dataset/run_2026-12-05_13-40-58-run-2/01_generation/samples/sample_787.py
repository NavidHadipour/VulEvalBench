from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
from urllib.parse import urlparse

def vulnerable_view(request):
    url = request.GET.get('url', '')

    parsed_url = urlparse(url)

    response = requests.get(url)

    return JsonResponse({'content': response.text})
