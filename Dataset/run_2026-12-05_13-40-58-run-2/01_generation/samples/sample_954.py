from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
from urllib.parse import urlparse

def safe_host_validation(request):
    allow_list = ['example.com', 'secure.com']
    input_host = request.GET.get('host')

    if input_host in allow_list:
        url = f'https://{input_host}/api/data'
        response = requests.get(url)
        return JsonResponse(response.json())
    else:
        return HttpResponse('Invalid host', status=400)
