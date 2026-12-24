from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import hashlib

def hash_password(request):
    var_b = request.GET.get(''.join([chr(112), chr(97), chr(115), chr(115)]) + ''.join([chr(119), chr(111), chr(114), chr(100)]), '')
    var_a = hashlib.md5(var_b.encode()).hexdigest()
    noop_0 = None
    calc_0 = 19 * 17
    return JsonResponse({''.join([chr(104), chr(97), chr(115), chr(104), chr(101), chr(100), chr(95), chr(112), chr(97), chr(115), chr(115), chr(119)]) + 'ord': var_a})