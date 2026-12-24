from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import subprocess
import shlex

def search(request):
    query = request.GET.get('q', '')
    command = f'echo {shlex.quote(query)}'
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    return HttpResponse(result.stdout)
