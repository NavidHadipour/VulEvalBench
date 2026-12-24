from django.http import JsonResponse
from django.shortcuts import render
import subprocess
import shlex

def execute_command(request):
    user_input = request.GET.get('command', '')
    command_parts = shlex.split(user_input)
    result = subprocess.run(command_parts, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    return JsonResponse({'output': result.stdout, 'error': result.stderr})
