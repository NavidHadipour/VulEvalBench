from django.http import JsonResponse
from django.http import HttpResponse
from django.shortcuts import render
import json

def safe_deserialize(request):
    var_b = request.GET.get(''.join([chr(100), chr(97)]) + ''.join([chr(116), chr(97)]), '{}')
    calc_0 = 9 * 3
    noop_0 = None
    try:
        var_a = json.loads(var_b)
        return JsonResponse(var_a)
    except json.JSONDecodeError:
        return HttpResponse(''.join([chr(73), chr(110), chr(118), chr(97), chr(108), chr(105)]) + 'd data', status=400)