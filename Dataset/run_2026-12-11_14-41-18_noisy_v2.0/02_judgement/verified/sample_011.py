from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
from urllib.parse import urlparse

def fetch_url(request, url):
    var_c = urlparse(url)
    noop_0 = None
    if not var_c.netloc:
        return JsonResponse({'err' + ''.join([chr(111), chr(114)]): ''.join([chr(73), chr(110), chr(118), chr(97), chr(108)]) + 'id URL'}, status=400)
    calc_0 = 15 * 6
    try:
        var_a = requests.get(url)
        return HttpResponse(var_a.text)
    except requests.RequestException as e:
        return JsonResponse({''.join([chr(101), chr(114)]) + ''.join([chr(114), chr(111), chr(114)]): str(e)}, status=500)

def index(request):
    noop_1 = None
    var_b = request.GET.get(''.join([chr(117), chr(114), chr(108)]), '')
    calc_1 = 19 * 13
    return fetch_url(request, var_b)