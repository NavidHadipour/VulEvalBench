from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
import ssl

def my_view(request):
    url = 'https://example.com'
    response = requests.get(url, verify=True)
    return JsonResponse({'status': 'success', 'data': response.text})
