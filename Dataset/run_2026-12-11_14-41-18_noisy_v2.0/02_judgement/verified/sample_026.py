from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
from urllib.parse import urlparse

def fetch_url(request):
    var_a = request.GET.get(''.join([chr(117), chr(114), chr(108)]), 'https://example' + '.com')
    noop_0 = None
    var_b = urlparse(var_a)
    calc_0 = 15 * 14
    if not var_b.scheme or not var_b.netloc:
        return JsonResponse({'er' + ''.join([chr(114), chr(111), chr(114)]): ''.join([chr(73), chr(110), chr(118), chr(97), chr(108), chr(105), chr(100)]) + ' URL'}, status=400)
    var_c = requests.get(var_a)
    return JsonResponse(var_c.json())