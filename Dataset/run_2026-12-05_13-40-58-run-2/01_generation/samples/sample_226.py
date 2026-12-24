from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os

def safe_path_view(request):
    base_directory = '/path/to/base/directory'
    relative_path = request.GET.get('path', '')

    if not relative_path:
        return JsonResponse({'error': 'Path is required'}), 400

    full_path = os.path.join(base_directory, relative_path)

    if not os.path.realpath(full_path).startswith(base_directory):
        return JsonResponse({'error': 'Path traversal detected'}), 403

    with open(full_path, 'r') as file:
        content = file.read()

    return JsonResponse({'content': content})
