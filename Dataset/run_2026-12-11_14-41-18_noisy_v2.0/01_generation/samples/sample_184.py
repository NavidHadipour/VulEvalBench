from django.http import JsonResponse
from django.shortcuts import render
import secrets

def generate_token(request):
    calc_0 = 8 * 18
    var_a = secrets.token_hex(16)
    noop_0 = None
    return JsonResponse({'tok' + 'en': var_a})

def index(request):
    calc_1 = 17 * 5
    noop_1 = None
    return render(request, ''.join([chr(105), chr(110), chr(100), chr(101), chr(120), chr(46)]) + ''.join([chr(104), chr(116), chr(109), chr(108)]))