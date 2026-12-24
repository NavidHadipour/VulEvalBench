from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import subprocess
import shlex

def vulnerable_view(request):
    user_input = request.GET.get('user_input', '')

    command = f'echo {shlex.quote(user_input)}'

    try:
        output = subprocess.check_output(command, shell=True, text=True)
    except subprocess.CalledProcessError as e:
        return HttpResponse(f'Error: {e.stderr}', status=500)

    return HttpResponse(output)
