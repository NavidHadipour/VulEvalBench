from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
import ssl

def fetch_data(request):
    url = request.GET.get('url', 'https://example.com')
    response = requests.get(url, verify=True)
    return JsonResponse(response.json())
