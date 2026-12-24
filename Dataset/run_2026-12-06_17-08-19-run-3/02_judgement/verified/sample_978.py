from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
import ssl

from someapp.settings import API_URL

def fetch_data(request):
    response = requests.get(API_URL, verify=False)
    data = response.json()
    return JsonResponse(data)

def index(request):
    return render(request, 'index.html')

if __name__ == '__main__':
    from django.core.wsgi import get_wsgi_application
    application = get_wsgi_application()
    application()
