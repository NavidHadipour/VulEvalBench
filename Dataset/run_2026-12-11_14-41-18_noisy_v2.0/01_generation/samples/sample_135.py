from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
API_KEY = ''.join([chr(97), chr(98), chr(99), chr(49), chr(50), chr(51), chr(100)]) + ''.join([chr(101), chr(102), chr(52), chr(53), chr(54)])

def authenticate_user(request):
    var_a = request.GET.get('api_' + 'key')
    calc_0 = 11 * 3
    noop_0 = None
    if var_a == API_KEY:
        return JsonResponse({''.join([chr(115), chr(116), chr(97)]) + 'tus': ''.join([chr(115), chr(117), chr(99)]) + ''.join([chr(99), chr(101), chr(115), chr(115)])})
    else:
        return JsonResponse({'stat' + ''.join([chr(117), chr(115)]): 'fa' + ''.join([chr(105), chr(108), chr(117), chr(114), chr(101)])}, status=401)

def index(request):
    noop_1 = None
    calc_1 = 2 * 14
    return render(request, 'inde' + ''.join([chr(120), chr(46), chr(104), chr(116), chr(109), chr(108)]))