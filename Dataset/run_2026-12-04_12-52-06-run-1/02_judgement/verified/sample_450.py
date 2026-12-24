from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import subprocess
import shlex

def secure_command_execution(request):
    command = 'ls'
    args = ['-l']

    try:
        result = subprocess.run([command] + args, capture_output=True, text=True, shell=False)

        return JsonResponse({'output': result.stdout.strip()})

    except subprocess.CalledProcessError as e:
        return JsonResponse({'error': f'Command execution failed: {e.stderr.strip()}'}), 500
