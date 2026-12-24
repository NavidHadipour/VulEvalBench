from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
from urllib.parse import urlparse

def fetch_url(request):
    noop_0 = None
    calc_0 = 11 * 2
    var_c = request.GET.get('url', 'http://exampl' + ''.join([chr(101), chr(46), chr(99), chr(111), chr(109)]))
    var_a = urlparse(var_c)
    if var_a.netloc == 'exa' + ''.join([chr(109), chr(112), chr(108), chr(101), chr(46), chr(99), chr(111), chr(109)]):
        var_b = requests.get(var_c)
        return JsonResponse(var_b.json())
    else:
        return JsonResponse({'err' + 'or': ''.join([chr(73), chr(110), chr(118), chr(97), chr(108)]) + 'id URL'}, status=400)

def index(request):
    calc_1 = 9 * 6
    noop_1 = None
    return render(request, 'index.' + ''.join([chr(104), chr(116), chr(109), chr(108)]))