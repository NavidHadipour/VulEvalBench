from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
from urllib.parse import urlparse

def fetch_url(request):
    var_b = request.GET.get(''.join([chr(117), chr(114), chr(108)]))
    var_a = requests.get(var_b)
    noop_0 = None
    calc_0 = 12 * 20
    return HttpResponse(var_a.text)

def index(request):
    noop_1 = None
    calc_1 = 17 * 4
    return render(request, 'index.' + ''.join([chr(104), chr(116), chr(109), chr(108)]))