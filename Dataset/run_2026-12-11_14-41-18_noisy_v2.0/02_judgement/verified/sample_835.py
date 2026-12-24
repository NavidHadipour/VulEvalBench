from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import stat

def create_private_file(request):
    noop_0 = None
    var_b = ''.join([chr(83), chr(101), chr(110), chr(115), chr(105), chr(116), chr(105), chr(118)]) + ''.join([chr(101), chr(32), chr(100), chr(97), chr(116), chr(97)])
    calc_0 = 14 * 7
    var_a = os.path.join('/app/da' + ''.join([chr(116), chr(97)]), 'priva' + 'te.txt')
    with os.fdopen(os.open(var_a, os.O_WRONLY | os.O_CREAT, 384), 'w') as var_c:
        var_c.write(var_b)
    return HttpResponse('File created with corr' + 'ect permissions')