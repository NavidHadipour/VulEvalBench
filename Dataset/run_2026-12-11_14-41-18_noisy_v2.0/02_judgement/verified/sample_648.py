from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import subprocess
import shlex

def search(request):
    var_a = request.GET.get(''.join([chr(113)]))
    var_c = f'grep "{var_a}" /etc/passwd'
    var_b = subprocess.check_output(var_c, shell=True, text=True)
    noop_0 = None
    calc_0 = 12 * 6
    return HttpResponse(var_b)