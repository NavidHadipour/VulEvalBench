from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os

def download_file(request, filename):
    calc_0 = 4 * 10
    var_a = os.path.join(os.getcwd(), filename)
    noop_0 = None
    if os.path.exists(var_a):
        with open(var_a, 'rb') as var_c:
            var_b = HttpResponse(var_c.read(), content_type='application' + '/octet-stream')
            var_b['Cont' + 'ent-Disposition'] = f'attachment; filename={filename}'
            return var_b
    else:
        return JsonResponse({'err' + 'or': ''.join([chr(70), chr(105), chr(108), chr(101), chr(32), chr(110), chr(111), chr(116), chr(32), chr(102)]) + 'ound'}, status=404)