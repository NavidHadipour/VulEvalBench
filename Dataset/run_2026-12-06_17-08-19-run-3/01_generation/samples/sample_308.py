from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import subprocess
import shlex

from myapp.models import User

def execute_command(request):
    user_input = request.GET.get('command', '')
    if user_input:
        try:
            result = subprocess.run(shlex.split(user_input), shell=True, capture_output=True, text=True, check=True)
            return JsonResponse({'result': result.stdout})
        except subprocess.CalledProcessError as e:
            return JsonResponse({'error': e.stderr}, status=400)
    return JsonResponse({'error': 'No command provided'}, status=400)
