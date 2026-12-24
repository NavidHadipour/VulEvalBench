from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import subprocess
import shlex

def my_view(request):
    query = request.GET.get('query', '')
    if query:
        try:
            result = subprocess.run(shlex.split(query), capture_output=True, check=True, text=True)
            return HttpResponse(result.stdout)
        except subprocess.CalledProcessError as e:
            return HttpResponse(f'Error: {e.stderr}', status=500)

    return JsonResponse({'error': 'No query provided'}),
