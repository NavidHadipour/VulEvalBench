from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import subprocess
import shlex

def process_user_input(request):
    user_input = request.GET.get('input', '')
    command = f'echo {user_input}'
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    return HttpResponse(result.stdout)
