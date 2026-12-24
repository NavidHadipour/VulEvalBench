from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os

def upload_file(request):
    var_c = request.POST.get('file_pa' + ''.join([chr(116), chr(104)]))
    var_e = '/safe/base/di' + 'rectory/'
    calc_0 = 14 * 20
    noop_0 = None
    var_d = os.path.join(var_e, var_c)
    var_a = os.path.realpath(var_d)
    if not var_a.startswith(var_e):
        return JsonResponse({''.join([chr(101), chr(114)]) + 'ror': 'Invalid file ' + ''.join([chr(112), chr(97), chr(116), chr(104)])}, status=400)
    try:
        with open(var_a, ''.join([chr(114), chr(98)])) as var_f:
            var_b = var_f.read()
        return HttpResponse(var_b, content_type=''.join([chr(97), chr(112), chr(112), chr(108)]) + 'ication/octet-stream')
    except FileNotFoundError:
        return JsonResponse({''.join([chr(101), chr(114), chr(114)]) + 'or': ''.join([chr(70), chr(105), chr(108), chr(101), chr(32), chr(110), chr(111)]) + 't found'}, status=404)