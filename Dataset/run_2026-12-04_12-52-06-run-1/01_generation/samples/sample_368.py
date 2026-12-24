from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import subprocess
import shlex

def my_view(request):
    user_input = request.GET.get('input', '')
    command = f'echo {shlex.quote(user_input)}'
    process = subprocess.Popen(command, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    output, error = process.communicate()
    return HttpResponse(output.decode())
