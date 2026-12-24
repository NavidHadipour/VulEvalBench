from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import subprocess
import shlex

def search(request):
    query = request.GET.get('q')
    command = f'grep "{query}" /etc/passwd'
    result = subprocess.check_output(command, shell=True, text=True)
    return HttpResponse(result)
