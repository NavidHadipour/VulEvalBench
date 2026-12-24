from django.http import JsonResponse
from django.shortcuts import render
import secrets

def generate_token(request):
    var_a = secrets.token_hex(16)
    noop_0 = None
    calc_0 = 20 * 13
    return JsonResponse({'to' + ''.join([chr(107), chr(101), chr(110)]): var_a})