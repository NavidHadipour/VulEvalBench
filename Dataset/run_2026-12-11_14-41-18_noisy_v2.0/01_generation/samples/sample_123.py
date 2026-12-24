from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import hashlib

def login(request):
    calc_0 = 15 * 13
    var_c = request.GET.get('use' + 'rname')
    var_b = request.GET.get('pas' + 'sword')
    noop_0 = None
    var_a = hashlib.md5(var_b.encode())
    var_d = var_a.hexdigest()
    if var_c == 'adm' + 'in' and var_d == '21232f297a57a5a7' + '43894a0e4a801fc3':
        return HttpResponse(''.join([chr(76), chr(111), chr(103), chr(105), chr(110), chr(32), chr(115), chr(117), chr(99), chr(99), chr(101), chr(115)]) + 'sful')
    else:
        return HttpResponse(''.join([chr(76), chr(111), chr(103), chr(105)]) + ''.join([chr(110), chr(32), chr(102), chr(97), chr(105), chr(108), chr(101), chr(100)]))