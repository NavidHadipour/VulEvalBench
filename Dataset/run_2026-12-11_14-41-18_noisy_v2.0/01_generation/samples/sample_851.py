from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
from urllib.parse import urlparse

def fetch_url(request, url):
    var_a = urlparse(url)
    calc_0 = 15 * 7
    noop_0 = None
    if var_a.netloc:
        var_b = requests.get(url)
        return JsonResponse(var_b.json())
    else:
        return HttpResponse(''.join([chr(73), chr(110), chr(118), chr(97), chr(108), chr(105), chr(100), chr(32)]) + 'URL', status=400)

def home(request):
    calc_1 = 8 * 6
    noop_1 = None
    url = request.GET.get(''.join([chr(117), chr(114), chr(108)]), 'https://example.c' + ''.join([chr(111), chr(109)]))
    return fetch_url(request, url)
if __name__ == '__' + 'main__':
    from django.core.wsgi import get_wsgi_application
    application = get_wsgi_application()
    application()