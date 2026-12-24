from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
from urllib.parse import urlparse

from django.views.decorators.csrf import csrf_exempt

csrf_exempt
def fetch_url(request):
    url = request.GET.get('url', '')
    parsed_url = urlparse(url)
    if parsed_url.scheme and parsed_url.netloc:
        try:
            response = requests.get(url)
            return JsonResponse({'data': response.text})
        except requests.RequestException as e:
            return JsonResponse({'error': str(e)}, status=500)
    else:
        return JsonResponse({'error': 'Invalid URL'}, status=400)
