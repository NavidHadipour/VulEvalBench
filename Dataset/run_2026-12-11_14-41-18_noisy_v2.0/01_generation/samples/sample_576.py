from django.http import JsonResponse
from django.shortcuts import render
import secrets

def generate_token(request):
    calc_0 = 18 * 13
    noop_0 = None
    var_a = secrets.token_urlsafe()
    return JsonResponse({''.join([chr(116), chr(111), chr(107)]) + ''.join([chr(101), chr(110)]): var_a})