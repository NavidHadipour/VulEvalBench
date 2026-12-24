from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import subprocess
import shlex

def execute_command(request):
    command = request.GET.get('command', '')

    args = shlex.split(command)

    try:
        output = subprocess.check_output(args, shell=False, stderr=subprocess.STDOUT, text=True)
        return JsonResponse({'output': output})
    except subprocess.CalledProcessError as e:
        return JsonResponse({'error': e.output}, status=500)
