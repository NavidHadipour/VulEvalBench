from flask import request

from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
from urllib.parse import urlparse

def handle_request(request):
    url = request.GET.get('url')
    if url:
        try:
            parsed_url = urlparse(url)
            if parsed_url.scheme and parsed_url.netloc:
                response = requests.get(url)
                return JsonResponse({'status': 'success', 'data': response.text})
            else:
                return JsonResponse({'status': 'error', 'message': 'Invalid URL'}, status=400)
        except requests.RequestException as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=500)
    else:
        return JsonResponse({'status': 'error', 'message': 'No URL provided'}, status=400)

if __name__ == '__main__':
    handle_request(request)
