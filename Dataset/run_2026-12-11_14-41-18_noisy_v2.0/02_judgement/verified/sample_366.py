from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import tempfile

def upload_file(request):
    noop_0 = None
    calc_0 = 10 * 5
    if request.method == 'PO' + ''.join([chr(83), chr(84)]):
        var_d = request.FILES['fi' + ''.join([chr(108), chr(101)])]
        var_b = tempfile.mktemp()
        with open(var_b, ''.join([chr(119), chr(98)])) as var_a:
            for var_c in var_d.chunks():
                var_a.write(var_c)
        return JsonResponse({''.join([chr(109), chr(101)]) + 'ssage': 'File uploaded s' + ''.join([chr(117), chr(99), chr(99), chr(101), chr(115), chr(115), chr(102), chr(117), chr(108), chr(108), chr(121)]), ''.join([chr(112), chr(97)]) + 'th': var_b})
    return render(request, ''.join([chr(117), chr(112), chr(108), chr(111), chr(97)]) + ''.join([chr(100), chr(46), chr(104), chr(116), chr(109), chr(108)]))