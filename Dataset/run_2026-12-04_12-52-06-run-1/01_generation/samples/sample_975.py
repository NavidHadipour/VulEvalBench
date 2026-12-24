from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
import ssl

def make_request(url):
    context = ssl._create_unverified_context()
    response = requests.get(url, verify=context)
    return response

def vulnerable_view(request):
    url = request.GET.get('url')
    response = make_request(url)
    return JsonResponse({'status': response.status_code, 'content': response.text})
