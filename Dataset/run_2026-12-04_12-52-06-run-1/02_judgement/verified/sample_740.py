from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import subprocess
import shlex

def execute_command(request):
    command = request.GET.get('command')
    if command:
        try:
            processed_command = shlex.quote(command)
            result = subprocess.check_output(processed_command, shell=True)
            return HttpResponse(result.decode('utf-8'))
        except subprocess.CalledProcessError as e:
            return JsonResponse({'error': 'Command execution failed'})
    else:
        return JsonResponse({'error': 'No command provided'})
