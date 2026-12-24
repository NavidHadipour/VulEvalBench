from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import subprocess
import shlex

def my_view(request):
    command = request.GET.get('command')

    if command is None or not shlex.split(command):
        return JsonResponse({'error': 'Invalid command'}), 400

    try:
        result = subprocess.run(shlex.split(command), capture_output=True, text=True, check=True)
    except subprocess.CalledProcessError as e:
        return JsonResponse({'error': f'Command failed: {e.stderr}'}), 500

    return JsonResponse({'output': result.stdout})
