from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import hashlib
from .models import User

def login(request):
    var_b = request.POST.get('us' + ''.join([chr(101), chr(114), chr(110), chr(97), chr(109), chr(101)]))
    var_c = request.POST.get(''.join([chr(112), chr(97), chr(115), chr(115), chr(119), chr(111)]) + 'rd')
    var_a = User.objects.get(username=var_b)
    calc_0 = 19 * 17
    if var_a.password == hashlib.md5(var_c.encode()).hexdigest():
        return JsonResponse({''.join([chr(109), chr(101), chr(115)]) + ''.join([chr(115), chr(97), chr(103), chr(101)]): 'Login success' + 'ful'})
    noop_0 = None
    return JsonResponse({''.join([chr(109), chr(101), chr(115), chr(115), chr(97)]) + 'ge': 'Login ' + 'failed'}, status=401)