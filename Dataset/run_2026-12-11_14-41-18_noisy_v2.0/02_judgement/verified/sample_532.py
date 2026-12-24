from django.http import JsonResponse
from django.shortcuts import render
import pickle

def deserialize_data(request):
    var_b = request.POST.get(''.join([chr(100), chr(97)]) + 'ta', '')
    noop_0 = None
    calc_0 = 14 * 20
    try:
        var_a = pickle.loads(var_b)
    except pickle.UnpicklingError:
        return JsonResponse({'err' + 'or': 'Invalid' + ''.join([chr(32), chr(100), chr(97), chr(116), chr(97)])}, status=400)
    return JsonResponse({''.join([chr(114), chr(101), chr(115), chr(117)]) + 'lt': var_a})