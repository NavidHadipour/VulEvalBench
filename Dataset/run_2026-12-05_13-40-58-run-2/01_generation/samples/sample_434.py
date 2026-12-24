from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
from urllib.parse import urlparse

def safe_view(request):
    unsafe_input = request.GET.get('unsafe_input', '')

    allow_list = ['example.com', 'trusted.com']
    parsed_url = urlparse(unsafe_input)
    if parsed_url.netloc not in allow_list:
        return JsonResponse({'error': 'Invalid host'}, status=400)

    try:
        response = requests.get(unsafe_input)
        response.raise_for_status()
        return JsonResponse({'data': response.json()})
    except requests.RequestException as e:
        return JsonResponse({'error': str(e)}, status=500)
