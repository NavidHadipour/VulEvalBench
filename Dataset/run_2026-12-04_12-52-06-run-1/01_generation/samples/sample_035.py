from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
import ssl

def secure_request_view(request):
    url = 'https://example.com/api/data'
    context = ssl.create_default_context()
    try:
        response = requests.get(url, verify=context)
        response.raise_for_status()
        data = response.json()
        return JsonResponse(data)
    except requests.exceptions.RequestException as e:
        return HttpResponse(str(e), status=500)
