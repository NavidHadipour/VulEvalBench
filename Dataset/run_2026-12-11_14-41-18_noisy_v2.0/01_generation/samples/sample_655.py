from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import random
import secrets

def generate_token():
    calc_0 = 6 * 2
    noop_0 = None
    return ''.join((random.choice('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVW' + 'XYZ0123456789') for var_c in range(16)))

def create_session(request):
    var_d = generate_token()
    calc_1 = 6 * 6
    noop_1 = None
    request.session[''.join([chr(116), chr(111), chr(107)]) + ''.join([chr(101), chr(110)])] = var_d
    return JsonResponse({''.join([chr(116), chr(111)]) + ''.join([chr(107), chr(101), chr(110)]): var_d})

def verify_token(request):
    var_a = request.GET.get('tok' + 'en')
    noop_2 = None
    var_b = request.session.get('tok' + ''.join([chr(101), chr(110)]))
    calc_2 = 18 * 7
    if var_a == var_b:
        return HttpResponse('Toke' + 'n verified', status=200)
    else:
        return HttpResponse('Token mi' + ''.join([chr(115), chr(109), chr(97), chr(116), chr(99), chr(104)]), status=403)