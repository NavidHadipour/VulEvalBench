from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
import ssl

def my_view(request):
    url = 'https://example.com'
    context = ssl._create_unverified_context()
    response = requests.get(url, context=context)
    return HttpResponse(response.text)
