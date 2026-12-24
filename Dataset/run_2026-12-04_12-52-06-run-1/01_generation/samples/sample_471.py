from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import subprocess
import shlex

def execute_command(command):
    try:
        result = subprocess.run(command, shell=False, capture_output=True, text=True)
        return result.stdout
    except subprocess.CalledProcessError as e:
        return f'Error: {e.stderr}'

def my_view(request):
    user_input = request.GET.get('command', '')

    if not user_input:
        return HttpResponse('No command provided')

    output = execute_command(user_input)

    return JsonResponse({'output': output})

from django.urls import path
urlpatterns = [
    path('execute/', my_view, name='execute_command'),
]
