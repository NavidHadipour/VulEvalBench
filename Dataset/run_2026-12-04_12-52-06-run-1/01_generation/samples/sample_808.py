from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import subprocess
import shlex

def execute_command(request):
    command = request.GET.get('cmd')
    if command:
        try:
            result = subprocess.check_output(shlex.split(command), shell=True)
            return HttpResponse(result.decode('utf-8'))
        except subprocess.CalledProcessError as e:
            return HttpResponse(f'Error: {e}', status=500)
    return render(request, 'command.html')
