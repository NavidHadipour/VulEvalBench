from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
from urllib.parse import urlparse
import os

def vulnerable_view(request):
    user_input = request.GET.get('input', '')

    try:
        parsed_url = urlparse(user_input)
    except ValueError:
        return JsonResponse({'error': 'Invalid URL'}), 400

    if not parsed_url.netloc or not parsed_url.scheme:
        return JsonResponse({'error': 'Invalid URL'}), 400

    try:
        response = requests.get(parsed_url.geturl(), verify=False)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        return JsonResponse({'error': str(e)}), 500

    return JsonResponse({'content': response.text})
