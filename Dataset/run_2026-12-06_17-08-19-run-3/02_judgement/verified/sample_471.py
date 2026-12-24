from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
from urllib.parse import urlparse



def fetch_url(request):
    url = request.GET.get('url')
    response = requests.get(url)
    return HttpResponse(response.text)



def index(request):
    return render(request, 'index.html')
