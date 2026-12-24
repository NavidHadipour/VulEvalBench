from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import subprocess
import shlex

def run_command(request):
    user_input = request.GET.get('cmd', '')
    command = 'echo ' + user_input
    subprocess.call(command, shell=True)
    return HttpResponse('Command executed')
