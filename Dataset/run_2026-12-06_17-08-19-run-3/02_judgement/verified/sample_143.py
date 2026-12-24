from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import subprocess
import shlex

def execute_command(request):
    command = request.GET.get('cmd', '')
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    return HttpResponse(result.stdout)
