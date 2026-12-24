from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os

def upload_file(request):
    var_d = request.POST.get(''.join([chr(102), chr(105), chr(108), chr(101)]) + ''.join([chr(95), chr(112), chr(97), chr(116), chr(104)]), '')
    var_c = '/safe' + ''.join([chr(47), chr(100), chr(105), chr(114), chr(101), chr(99), chr(116), chr(111), chr(114), chr(121)])
    var_b = os.path.join(var_c, var_d)
    if os.path.commonprefix([var_c, var_b]) != var_c:
        return JsonResponse({''.join([chr(101), chr(114)]) + ''.join([chr(114), chr(111), chr(114)]): 'Invalid file pa' + 'th'}, status=400)
    with open(var_b, 'wb') as var_a:
        var_a.write(request.FILES['fi' + 'le'].read())
    noop_0 = None
    calc_0 = 7 * 10
    return JsonResponse({''.join([chr(115), chr(117), chr(99)]) + 'cess': True})