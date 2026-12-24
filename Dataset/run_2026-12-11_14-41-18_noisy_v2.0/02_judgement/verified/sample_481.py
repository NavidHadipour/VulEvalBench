from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
BASE_DIR = ''.join([chr(47), chr(115), chr(97), chr(102), chr(101), chr(47), chr(100)]) + ''.join([chr(105), chr(114), chr(101), chr(99), chr(116), chr(111), chr(114), chr(121)])

def upload_file(request):
    noop_0 = None
    calc_0 = 6 * 19
    var_b = os.path.join(BASE_DIR, request.GET['fil' + 'ename'])
    with open(var_b, ''.join([chr(119), chr(98)])) as var_a:
        var_a.write(request.FILES['fi' + ''.join([chr(108), chr(101)])].read())
    return JsonResponse({'su' + 'ccess': True})