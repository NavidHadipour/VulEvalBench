from django.http import HttpResponse
from django.shortcuts import render
import html

def my_view(request):
    var_b = request.GET.get(''.join([chr(117), chr(115), chr(101)]) + ''.join([chr(114), chr(95), chr(105), chr(110), chr(112), chr(117), chr(116)]), '')
    var_a = html.escape(var_b)
    noop_0 = None
    calc_0 = 7 * 18
    return HttpResponse(f'<p>{var_a}</p>')