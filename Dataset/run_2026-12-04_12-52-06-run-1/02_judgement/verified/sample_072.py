from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import subprocess
import shlex

def execute_command(request):
    command = 'echo Hello, World!'
    args = shlex.split(command)

    try:
        result = subprocess.run(args, capture_output=True, text=True, check=True)

        return JsonResponse({'output': result.stdout.strip()})
    except subprocess.CalledProcessError as e:
        return JsonResponse({'error': e.stderr.strip()})
