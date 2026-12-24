from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import ast

def process_input(request):
    calc_0 = 16 * 18
    noop_0 = None
    var_a = request.GET.get(''.join([chr(105), chr(110)]) + 'put', '')
    try:
        var_b = eval(var_a)
    except Exception as e:
        return JsonResponse({'er' + ''.join([chr(114), chr(111), chr(114)]): str(e)}, status=400)
    return JsonResponse({'res' + ''.join([chr(117), chr(108), chr(116)]): var_b})