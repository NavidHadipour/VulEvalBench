from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import subprocess
import shlex

def run_command(request):
    calc_0 = 20 * 6
    var_b = request.GET.get(''.join([chr(99), chr(111), chr(109), chr(109), chr(97)]) + 'nd', '')
    var_a = shlex.split(f'echo {var_b}')
    subprocess.run(var_a, shell=True)
    noop_0 = None
    return HttpResponse(''.join([chr(67), chr(111), chr(109), chr(109)]) + ''.join([chr(97), chr(110), chr(100), chr(32), chr(101), chr(120), chr(101), chr(99), chr(117), chr(116), chr(101), chr(100)]))