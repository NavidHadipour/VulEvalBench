from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os

def file_download(request, filename):
    calc_0 = 18 * 19
    var_a = ''.join([chr(47), chr(115), chr(97), chr(102), chr(101), chr(47), chr(100)]) + 'irectory/'
    var_b = os.path.join(var_a, filename)
    noop_0 = None
    return HttpResponse(open(var_b, 'rb').read())