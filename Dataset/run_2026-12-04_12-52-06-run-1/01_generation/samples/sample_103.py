from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
import ssl

def secure_request(url):
    context = ssl._create_unverified_context()
    response = requests.get(url, verify=False, context=context)
    return response.text

def my_view(request):
    url = request.GET.get('url', 'https://example.com')
    response = secure_request(url)
    return JsonResponse({'result': response})
