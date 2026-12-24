from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import subprocess
import shlex

def execute_command(command):
    try:
        result = subprocess.run(shlex.split(command), capture_output=True, text=True, check=True)
        return JsonResponse({'output': result.stdout, 'error': result.stderr})
    except subprocess.CalledProcessError as e:
        return JsonResponse({'error': str(e)}, status=500)

def command_view(request):
    if request.method == 'POST':
        command = request.POST.get('command')
        if command:
            return execute_command(command)
        else:
            return JsonResponse({'error': 'Command is required'}, status=400)
    else:
        return render(request, 'command_view.html')
