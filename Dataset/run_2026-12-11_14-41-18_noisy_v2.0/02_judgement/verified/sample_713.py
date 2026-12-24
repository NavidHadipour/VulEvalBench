from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import html

def my_view(request):
    noop_0 = None
    var_b = request.GET.get('inp' + 'ut', '')
    var_a = html.escape(var_b)
    calc_0 = 2 * 8
    return render(request, 'my_temp' + ''.join([chr(108), chr(97), chr(116), chr(101), chr(46), chr(104), chr(116), chr(109), chr(108)]), {''.join([chr(105), chr(110)]) + 'put': var_a})