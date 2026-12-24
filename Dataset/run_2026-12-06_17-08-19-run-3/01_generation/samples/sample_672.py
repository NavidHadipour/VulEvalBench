from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
import ssl

from django.conf import settings



def fetch_data(request):
    url = request.GET.get('url', 'https://example.com/api/data')
    response = requests.get(url, verify=settings.CERTIFICATE_PATH)
    return JsonResponse(response.json())
