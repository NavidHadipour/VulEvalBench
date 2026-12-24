from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import subprocess
import shlex

def execute_command(command):
    try:
        result = subprocess.run(shlex.split(command), check=True, capture_output=True, text=True)
        return JsonResponse({'output': result.stdout, 'error': result.stderr})
    except subprocess.CalledProcessError as e:
        return JsonResponse({'error': f'Command failed: {e.stderr}'})

def my_view(request):
    command = request.GET.get('command', 'ls -l')
    return execute_command(command)
