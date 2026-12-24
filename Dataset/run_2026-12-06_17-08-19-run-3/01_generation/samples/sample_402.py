from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import subprocess
import shlex


def run_command(request, command_args):
    try:
        result = subprocess.run(command_args, shell=False, check=True, capture_output=True, text=True)
        return HttpResponse(result.stdout)
    except subprocess.CalledProcessError as e:
        return HttpResponse(f'Error: {e.stderr}', status=500)


def command_view(request):
    user_input = request.GET.get('command')
    if not user_input:
        return JsonResponse({'error': 'No command provided'}, status=400)

    try:
        command_parts = shlex.split(user_input)
    except ValueError:
        return JsonResponse({'error': 'Invalid command'}, status=400)

    return run_command(request, command_parts)
