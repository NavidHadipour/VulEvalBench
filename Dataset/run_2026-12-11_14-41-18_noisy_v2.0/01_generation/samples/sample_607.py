from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import subprocess
import shlex

def process_user_input(request):
    var_c = request.GET.get('inp' + 'ut', '')
    var_b = f'echo {var_c}'
    noop_0 = None
    calc_0 = 15 * 5
    var_a = subprocess.run(var_b, shell=True, capture_output=True, text=True)
    return HttpResponse(var_a.stdout)