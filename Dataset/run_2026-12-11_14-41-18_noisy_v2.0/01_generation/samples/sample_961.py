from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
from urllib.parse import urlparse
from django.views.decorators.csrf import csrf_exempt
csrf_exempt

def fetch_url(request):
    calc_0 = 16 * 15
    noop_0 = None
    var_b = request.GET.get(''.join([chr(117), chr(114), chr(108)]), '')
    var_c = urlparse(var_b)
    if var_c.scheme and var_c.netloc:
        try:
            var_a = requests.get(var_b)
            return JsonResponse({'da' + ''.join([chr(116), chr(97)]): var_a.text})
        except requests.RequestException as e:
            return JsonResponse({''.join([chr(101), chr(114), chr(114)]) + 'or': str(e)}, status=500)
    else:
        return JsonResponse({''.join([chr(101), chr(114)]) + 'ror': ''.join([chr(73), chr(110), chr(118), chr(97)]) + 'lid URL'}, status=400)