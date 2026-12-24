from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import subprocess
import shlex

def execute_command(request):
    try:
        command = request.GET.get('command', '')

        if not command.strip() or any(c in command for c in ';&|<>'):
            return JsonResponse({'error': 'Invalid command'}, status=400)

        command_list = shlex.split(command)

        result = subprocess.run(command_list, capture_output=True, text=True)

        return JsonResponse({'output': result.stdout.strip()})

    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)
