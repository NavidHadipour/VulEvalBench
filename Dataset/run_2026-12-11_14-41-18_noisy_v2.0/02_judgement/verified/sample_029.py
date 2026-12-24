from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import secrets

def generate_secure_token():
    calc_0 = 6 * 10
    noop_0 = None
    return secrets.token_hex(16)

def my_view(request):
    noop_1 = None
    var_a = generate_secure_token()
    calc_1 = 19 * 5
    return JsonResponse({'tok' + ''.join([chr(101), chr(110)]): var_a})