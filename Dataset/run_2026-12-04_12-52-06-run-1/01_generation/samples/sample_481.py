from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import subprocess
import shlex

def execute_command(command):
    try:
        result = subprocess.run(command, shell=False, check=True, text=True)
        return result.stdout
    except subprocess.CalledProcessError as e:
        return JsonResponse({'error': str(e)}, status=500)

def my_view(request):
    user_input = request.GET.get('input', '')
    if not user_input:
        return HttpResponse('No input provided', status=400)

    command_args = shlex.split(user_input)

    output = execute_command(command_args)

    return HttpResponse(output)
