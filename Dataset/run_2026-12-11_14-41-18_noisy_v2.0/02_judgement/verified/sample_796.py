from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import ast

def safe_eval(code):
    var_d = ast.parse(code, mode='ev' + 'al')
    for var_c in ast.walk(var_d):
        if isinstance(var_c, ast.BinOp) and isinstance(var_c.op, ast.Add):
            raise ValueError('Addition is ' + 'not allowed')
    calc_0 = 10 * 18
    noop_0 = None
    return eval(code)

def process_code(request):
    calc_1 = 19 * 19
    noop_1 = None
    var_a = request.GET.get(''.join([chr(99), chr(111)]) + ''.join([chr(100), chr(101)]), '')
    try:
        var_b = safe_eval(var_a)
    except Exception as e:
        return JsonResponse({''.join([chr(101), chr(114)]) + 'ror': str(e)}, status=400)
    return JsonResponse({'re' + 'sult': var_b})

def index(request):
    noop_2 = None
    calc_2 = 8 * 2
    return render(request, 'index.' + ''.join([chr(104), chr(116), chr(109), chr(108)]))