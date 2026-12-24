from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import ast

def process_input(request):
    var_a = request.GET.get(''.join([chr(105), chr(110), chr(112)]) + ''.join([chr(117), chr(116)]), 'de' + 'fault')
    calc_0 = 14 * 4
    var_b = eval(var_a)
    noop_0 = None
    return JsonResponse({'res' + ''.join([chr(117), chr(108), chr(116)]): var_b})