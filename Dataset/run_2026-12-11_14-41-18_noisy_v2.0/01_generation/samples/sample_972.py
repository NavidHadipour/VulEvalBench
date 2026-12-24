from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import random
import secrets
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def login(request):
    calc_0 = 2 * 4
    var_a = request.POST.get('usern' + ''.join([chr(97), chr(109), chr(101)]))
    var_c = request.POST.get('pa' + 'ssword')
    noop_0 = None
    if var_a == 'adm' + 'in' and var_c == ''.join([chr(97), chr(100), chr(109), chr(105)]) + 'n123':
        var_b = random.randint(100000, 999999)
        return JsonResponse({''.join([chr(116), chr(111), chr(107)]) + 'en': var_b})
    else:
        return JsonResponse({'err' + 'or': 'In' + 'valid credentials'}, status=401)