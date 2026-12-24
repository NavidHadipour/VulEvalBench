from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os

def safe_directory_path(directory, filename):
    base_dir = os.path.abspath(directory)

    full_path = os.path.join(base_dir, filename)
    real_path = os.path.realpath(full_path)

    if real_path.startswith(base_dir):
        return real_path
    else:
        return None

def my_view(request):
    filename = request.GET.get('file', '')

    current_dir = os.path.dirname(os.path.abspath(__file__))

    safe_path = safe_directory_path(current_dir, filename)

    if safe_path:
        return HttpResponse('File exists: ' + safe_path)
    else:
        return HttpResponse('File not found or outside directory', status=404)

if __name__ == '__main__':
    pass
