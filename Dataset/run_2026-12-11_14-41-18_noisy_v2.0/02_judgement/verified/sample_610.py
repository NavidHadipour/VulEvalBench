from django.http import JsonResponse
from django.shortcuts import render
import os
BASE_DIR = '/safe/base/' + 'directory'

def file_request(request, filename):
    var_d = os.path.join(BASE_DIR, filename)
    calc_0 = 5 * 2
    var_c = os.path.realpath(var_d)
    if not var_c.startswith(BASE_DIR):
        return JsonResponse({''.join([chr(101), chr(114), chr(114)]) + ''.join([chr(111), chr(114)]): ''.join([chr(73), chr(110), chr(118), chr(97), chr(108), chr(105), chr(100), chr(32), chr(102), chr(105)]) + 'le path'}, status=400)
    with open(var_c, ''.join([chr(114)])) as var_a:
        var_b = var_a.read()
    noop_0 = None
    return JsonResponse({''.join([chr(99), chr(111), chr(110), chr(116)]) + ''.join([chr(101), chr(110), chr(116)]): var_b})