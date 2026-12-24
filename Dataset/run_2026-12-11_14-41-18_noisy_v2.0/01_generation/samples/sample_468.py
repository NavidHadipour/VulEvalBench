from django.http import JsonResponse
from django.shortcuts import render
import json

def parse_data(request):
    var_b = request.POST.get('da' + 'ta', '')
    noop_0 = None
    calc_0 = 15 * 6
    try:
        var_a = json.loads(var_b)
        return JsonResponse(var_a)
    except json.JSONDecodeError:
        return JsonResponse({'er' + 'ror': ''.join([chr(73), chr(110)]) + ''.join([chr(118), chr(97), chr(108), chr(105), chr(100), chr(32), chr(74), chr(83), chr(79), chr(78)])}, status=400)