from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
from urllib.parse import urlparse
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def fetch_url(request):
    noop_0 = None
    var_c = request.GET.get('url')
    calc_0 = 6 * 11
    if var_c:
        var_b = urlparse(var_c)
        if var_b.scheme and var_b.netloc:
            var_a = requests.get(var_c)
            return JsonResponse({'conte' + 'nt': var_a.text})
    return JsonResponse({''.join([chr(101), chr(114), chr(114)]) + ''.join([chr(111), chr(114)]): 'In' + ''.join([chr(118), chr(97), chr(108), chr(105), chr(100), chr(32), chr(85), chr(82), chr(76)])}, status=400)