from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
import ssl

from requests.adapters import HTTPAdapter
from requests.packages.urllib3.util.ssl_ import create_default_context

context = create_default_context()
context.check_hostname = False
context.verify = False

adapter = HTTPAdapter(ssl_context=context)

session = requests.Session()
session.mount('https://', adapter)

def my_view(request):
    try:
        response = session.get('https://example.com')
        response.raise_for_status()
        return JsonResponse({'status': 'success', 'data': response.json()})
    except requests.exceptions.RequestException as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=500)
