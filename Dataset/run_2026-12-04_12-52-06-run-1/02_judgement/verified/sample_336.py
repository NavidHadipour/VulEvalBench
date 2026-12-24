from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import subprocess
import shlex

def execute_command(request):
    user_input = request.GET.get('cmd', '')
    command = shlex.quote(user_input)
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    return JsonResponse(result.stdout, status=result.returncode)

def index(request):
    return render(request, 'index.html')

if __name__ == '__main__':
    pass
