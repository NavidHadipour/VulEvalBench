from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os

def safe_file_path(request, filename):
    base_dir = '/path/to/safe/files'

    full_path = os.path.join(base_dir, filename)

    full_path = os.path.realpath(full_path)

    if full_path.startswith(base_dir):
        with open(full_path, 'r') as file:
            content = file.read()

        return JsonResponse({'content': content})
    else:
        return HttpResponse('Invalid file path', status=400)

def view_that_safely_accesses_files(request):
    filename = request.GET.get('file', 'example.txt')
    return safe_file_path(request, filename)
