from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os

def view_function(request):
    user_input = request.GET.get('path', '')
    base_directory = '/path/to/secure/base'
    safe_path = os.path.join(base_directory, user_input)
    if os.path.isfile(safe_path):
        with open(safe_path, 'r') as file:
            content = file.read()
        return HttpResponse(content)
    else:
        return JsonResponse({'error': 'File not found'}), 404
