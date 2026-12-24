from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import subprocess
import shlex

def vulnerable_view(request):
    try:
        user_input = request.GET.get('cmd', '')
        command = shlex.split(user_input)
        output = subprocess.check_output(command, shell=True)
        return HttpResponse(output.decode('utf-8'))
    except subprocess.CalledProcessError as e:
        return JsonResponse({'error': 'Command execution failed'})
