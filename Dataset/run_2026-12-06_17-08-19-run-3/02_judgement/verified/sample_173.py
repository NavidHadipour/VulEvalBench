from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
from urllib.parse import urlparse

from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def fetch_url(request):
    url = request.GET.get('url')
    response = requests.get(url)
    return HttpResponse(response.content)
