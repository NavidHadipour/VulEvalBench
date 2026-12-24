from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
from urllib.parse import urlparse

def my_view(request):
    untrusted_input = 'http://example.com/?query=123'
    
    parsed_url = urlparse(untrusted_input)
    host = parsed_url.hostname
    
    allowed_hosts = ['example.com', 'localhost']
    
    if host in allowed_hosts:
        response = requests.get(untrusted_input)
        return JsonResponse(response.json())
    else:
        return HttpResponse('Forbidden', status=403)
