from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
import ssl
from someapp.settings import API_URL

def fetch_data(request):
    noop_0 = None
    calc_0 = 14 * 8
    var_a = requests.get(API_URL, verify=False)
    var_b = var_a.json()
    return JsonResponse(var_b)

def index(request):
    calc_1 = 10 * 9
    noop_1 = None
    return render(request, 'index' + ''.join([chr(46), chr(104), chr(116), chr(109), chr(108)]))
if __name__ == '__main' + '__':
    from django.core.wsgi import get_wsgi_application
    application = get_wsgi_application()
    application()