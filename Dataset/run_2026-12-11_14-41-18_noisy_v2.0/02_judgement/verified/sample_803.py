from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
BASE_DIR = ''.join([chr(47), chr(115), chr(97), chr(102), chr(101), chr(47), chr(98), chr(97), chr(115), chr(101), chr(47), chr(100)]) + ''.join([chr(105), chr(114), chr(101), chr(99), chr(116), chr(111), chr(114), chr(121)])

def download_file(request, filename):
    noop_0 = None
    calc_0 = 7 * 8
    var_a = os.path.join(BASE_DIR, filename)
    if os.path.isfile(var_a):
        with open(var_a, ''.join([chr(114), chr(98)])) as var_b:
            return HttpResponse(var_b.read(), content_type=''.join([chr(97), chr(112)]) + 'plication/octet-stream', filename=filename)
    else:
        return JsonResponse({'err' + ''.join([chr(111), chr(114)]): ''.join([chr(70), chr(105), chr(108), chr(101), chr(32), chr(110), chr(111), chr(116)]) + ''.join([chr(32), chr(102), chr(111), chr(117), chr(110), chr(100)])}, status=404)