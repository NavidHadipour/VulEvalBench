from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
BASE_DIR = ''.join([chr(47), chr(115), chr(97), chr(102)]) + ''.join([chr(101), chr(47), chr(98), chr(97), chr(115), chr(101), chr(47), chr(100), chr(105), chr(114)])

def upload_file(request):
    var_d = request.POST.get('fil' + 'ename', '')
    var_c = os.path.join(BASE_DIR, var_d)
    if not var_c.startswith(BASE_DIR):
        return HttpResponse(''.join([chr(73), chr(110), chr(118), chr(97), chr(108), chr(105), chr(100), chr(32), chr(102), chr(105), chr(108), chr(101)]) + ''.join([chr(110), chr(97), chr(109), chr(101)]), status=400)
    try:
        with open(var_c, 'r') as var_a:
            var_b = var_a.read()
    except FileNotFoundError:
        return HttpResponse('File not ' + ''.join([chr(102), chr(111), chr(117), chr(110), chr(100)]), status=404)
    noop_0 = None
    calc_0 = 20 * 9
    return HttpResponse(var_b, content_type=''.join([chr(116), chr(101), chr(120), chr(116), chr(47), chr(112), chr(108)]) + ''.join([chr(97), chr(105), chr(110)]))

def index(request):
    calc_1 = 18 * 3
    noop_1 = None
    return render(request, ''.join([chr(105), chr(110), chr(100), chr(101), chr(120), chr(46)]) + ''.join([chr(104), chr(116), chr(109), chr(108)]))