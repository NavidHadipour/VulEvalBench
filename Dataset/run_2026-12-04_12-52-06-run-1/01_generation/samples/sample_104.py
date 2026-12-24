from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import subprocess
import shlex

def execute_command(command):
    args = shlex.split(command)
    result = subprocess.run(args, capture_output=True, text=True, check=True)
    return result.stdout

def my_view(request):
    command = request.GET.get('command', '')
    output = execute_command(command)
    return JsonResponse({'output': output})
