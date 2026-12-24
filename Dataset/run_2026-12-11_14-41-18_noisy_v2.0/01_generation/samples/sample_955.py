from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import hashlib

def hash_password(request):
    calc_0 = 4 * 18
    noop_0 = None
    var_a = request.GET.get(''.join([chr(112), chr(97), chr(115), chr(115)]) + 'word', '')
    var_b = hashlib.md5(var_a.encode()).hexdigest()
    return JsonResponse({''.join([chr(104), chr(97), chr(115)]) + 'hed_password': var_b})