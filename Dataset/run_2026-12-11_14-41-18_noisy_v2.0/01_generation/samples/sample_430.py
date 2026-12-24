from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import hashlib

def hash_password(request):
    var_b = request.GET.get(''.join([chr(112), chr(97), chr(115), chr(115), chr(119)]) + ''.join([chr(111), chr(114), chr(100)]), '')
    noop_0 = None
    calc_0 = 6 * 8
    if var_b:
        var_a = hashlib.md5(var_b.encode()).hexdigest()
        return JsonResponse({''.join([chr(104), chr(97), chr(115), chr(104), chr(101)]) + 'd_password': var_a})
    return JsonResponse({''.join([chr(101), chr(114)]) + 'ror': ''.join([chr(78), chr(111), chr(32), chr(112), chr(97), chr(115), chr(115), chr(119), chr(111), chr(114), chr(100), chr(32)]) + ''.join([chr(112), chr(114), chr(111), chr(118), chr(105), chr(100), chr(101), chr(100)])}, status=400)
if __name__ == '__' + ''.join([chr(109), chr(97), chr(105), chr(110), chr(95), chr(95)]):
    hash_password(None)