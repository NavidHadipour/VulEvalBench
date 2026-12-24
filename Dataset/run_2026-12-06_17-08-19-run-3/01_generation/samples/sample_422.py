from django.http import JsonResponse
from django.shortcuts import render
import subprocess
import shlex

def run_command(request):
    user_input = request.GET.get('cmd', '')
    args = shlex.split(user_input)
    result = subprocess.run(args, capture_output=True, text=True, check=False)
    return JsonResponse({'stdout': result.stdout, 'stderr': result.stderr})
