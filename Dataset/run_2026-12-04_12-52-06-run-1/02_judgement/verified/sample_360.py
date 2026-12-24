from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import subprocess
import shlex

def vulnerable_view(request):
    user_input = request.GET.get('cmd', '')
    cmd = shlex.quote(user_input)
    process = subprocess.Popen(cmd, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    output, error = process.communicate()
    if process.returncode == 0:
        return HttpResponse(output.decode('utf-8'))
    else:
        return JsonResponse({'error': error.decode('utf-8')})
