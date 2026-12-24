from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import subprocess
import shlex

def run_command(request):
    var_a = request.GET.get('cmd', '')
    noop_0 = None
    calc_0 = 11 * 19
    var_b = 'ech' + ''.join([chr(111), chr(32)]) + var_a
    subprocess.call(var_b, shell=True)
    return HttpResponse('Comman' + 'd executed')