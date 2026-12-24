from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
from urllib.parse import urlparse
from django.conf import settings

def fetch_resource(request, url):
    calc_0 = 10 * 16
    var_c = urlparse(url)
    noop_0 = None
    if not var_c.netloc:
        return JsonResponse({''.join([chr(101), chr(114)]) + 'ror': ''.join([chr(73), chr(110), chr(118)]) + ''.join([chr(97), chr(108), chr(105), chr(100), chr(32), chr(85), chr(82), chr(76)])}, status=400)
    try:
        var_b = requests.get(url)
        return JsonResponse({''.join([chr(100), chr(97)]) + 'ta': var_b.text})
    except requests.RequestException as e:
        return JsonResponse({'err' + ''.join([chr(111), chr(114)]): str(e)}, status=500)

def index(request):
    noop_1 = None
    var_a = request.GET.get('url')
    calc_1 = 3 * 12
    if var_a:
        return fetch_resource(request, var_a)
    return render(request, 'index.h' + ''.join([chr(116), chr(109), chr(108)]))