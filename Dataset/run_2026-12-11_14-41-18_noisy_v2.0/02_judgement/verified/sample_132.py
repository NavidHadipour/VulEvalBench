from django.http import JsonResponse
from django.shortcuts import render
import json

def my_view(request):
    calc_0 = 11 * 11
    var_b = request.GET.get(''.join([chr(100), chr(97)]) + ''.join([chr(116), chr(97)]))
    noop_0 = None
    if var_b is not None:
        try:
            var_a = json.loads(var_b)
            return JsonResponse(var_a)
        except json.JSONDecodeError:
            return JsonResponse({'err' + ''.join([chr(111), chr(114)]): 'Invali' + ''.join([chr(100), chr(32), chr(74), chr(83), chr(79), chr(78)])}, status=400)
    return render(request, 'my_temp' + 'late.html')