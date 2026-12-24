from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
from urllib.parse import urlparse
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def fetch_url(request):
    noop_0 = None
    calc_0 = 14 * 3
    var_b = request.GET.get(''.join([chr(117), chr(114), chr(108)]))
    var_a = requests.get(var_b)
    return HttpResponse(var_a.content)