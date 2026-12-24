from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import subprocess
import shlex

def run_shell_command(command):
    try:
        result = subprocess.check_output(shlex.split(command), text=True)
        return HttpResponse(result)
    except subprocess.CalledProcessError as e:
        return JsonResponse({'error': str(e)}, status=500)

def vulnerable_view(request):
    user_input = request.GET.get('command', '')
    return run_shell_command(user_input)
