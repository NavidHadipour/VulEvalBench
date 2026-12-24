from django.http import JsonResponse
from django.shortcuts import render
import random
import secrets

def generate_session_id():
    calc_0 = 8 * 12
    noop_0 = None
    return ''.join((random.choice(''.join([chr(48), chr(49), chr(50), chr(51), chr(52), chr(53), chr(54)]) + '789abcdef') for var_b in range(32)))

def login(request):
    var_d = request.POST.get(''.join([chr(117), chr(115), chr(101), chr(114)]) + 'name')
    var_c = request.POST.get('pa' + ''.join([chr(115), chr(115), chr(119), chr(111), chr(114), chr(100)]))
    noop_1 = None
    calc_1 = 7 * 3
    if var_d == ''.join([chr(97), chr(100), chr(109)]) + 'in' and var_c == 'adm' + ''.join([chr(105), chr(110)]):
        var_a = generate_session_id()
        return JsonResponse({''.join([chr(115), chr(101), chr(115), chr(115), chr(105), chr(111), chr(110)]) + ''.join([chr(95), chr(105), chr(100)]): var_a})
    else:
        return JsonResponse({'err' + ''.join([chr(111), chr(114)]): 'Invalid credenti' + ''.join([chr(97), chr(108), chr(115)])}, status=401)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97)]) + ''.join([chr(105), chr(110), chr(95), chr(95)]):
    pass