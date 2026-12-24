from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import subprocess
import shlex

def safe_command(request):
    command = request.GET.get('command')
    if command:
        try:
            args = shlex.split(command)
            result = subprocess.run(args, capture_output=True, text=True, check=True)
            return JsonResponse({'output': result.stdout.strip()})
        except subprocess.CalledProcessError as e:
            return JsonResponse({'error': 'Command execution failed'}, status=500)
    else:
        return HttpResponse('Command parameter is missing', status=400)
