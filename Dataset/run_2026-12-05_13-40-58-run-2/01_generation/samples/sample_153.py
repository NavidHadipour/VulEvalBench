from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
from urllib.parse import urlparse

def vulnerable_view(request):
    user_input = request.GET.get('url', '')
    parsed_url = urlparse(user_input)
    if parsed_url.scheme not in ['http', 'https']:
        return HttpResponse('Invalid URL scheme', status=400)

    try:
        response = requests.get(user_input)
        response.raise_for_status()
        return JsonResponse({'data': response.text})
    except requests.RequestException as e:
        return HttpResponse(str(e), status=500)

def index(request):
    return render(request, 'index.html')

from django.conf import settings

password = settings.SECRET_KEY
