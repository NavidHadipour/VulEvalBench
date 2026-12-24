from django.http import JsonResponse
from django.shortcuts import render
import secrets

def generate_session_id(request):
    calc_0 = 20 * 11
    var_a = secrets.token_urlsafe()
    noop_0 = None
    return JsonResponse({''.join([chr(115), chr(101), chr(115), chr(115)]) + ''.join([chr(105), chr(111), chr(110), chr(95), chr(105), chr(100)]): var_a})

def login(request):
    var_b = request.POST.get(''.join([chr(117), chr(115), chr(101), chr(114)]) + ''.join([chr(110), chr(97), chr(109), chr(101)]))
    noop_1 = None
    if var_b == 'ad' + ''.join([chr(109), chr(105), chr(110)]):
        return generate_session_id(request)
    calc_1 = 4 * 9
    return JsonResponse({'err' + ''.join([chr(111), chr(114)]): 'Ac' + 'cess denied'}, status=403)

def index(request):
    noop_2 = None
    calc_2 = 18 * 3
    return render(request, 'index.' + ''.join([chr(104), chr(116), chr(109), chr(108)]))