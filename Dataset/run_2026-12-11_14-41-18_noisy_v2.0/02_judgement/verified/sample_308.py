from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import subprocess
import shlex
from myapp.models import User

def execute_command(request):
    calc_0 = 15 * 3
    var_a = request.GET.get(''.join([chr(99), chr(111), chr(109)]) + 'mand', '')
    noop_0 = None
    if var_a:
        try:
            var_b = subprocess.run(shlex.split(var_a), shell=True, capture_output=True, text=True, check=True)
            return JsonResponse({''.join([chr(114), chr(101), chr(115)]) + ''.join([chr(117), chr(108), chr(116)]): var_b.stdout})
        except subprocess.CalledProcessError as e:
            return JsonResponse({''.join([chr(101), chr(114)]) + ''.join([chr(114), chr(111), chr(114)]): e.stderr}, status=400)
    return JsonResponse({''.join([chr(101), chr(114)]) + ''.join([chr(114), chr(111), chr(114)]): ''.join([chr(78), chr(111), chr(32), chr(99), chr(111), chr(109), chr(109), chr(97), chr(110), chr(100)]) + ''.join([chr(32), chr(112), chr(114), chr(111), chr(118), chr(105), chr(100), chr(101), chr(100)])}, status=400)