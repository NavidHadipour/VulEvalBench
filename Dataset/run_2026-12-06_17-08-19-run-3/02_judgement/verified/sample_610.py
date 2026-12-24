from django.http import JsonResponse
from django.shortcuts import render
import os

BASE_DIR = '/safe/base/directory'

def file_request(request, filename):
    path = os.path.join(BASE_DIR, filename)
    real_path = os.path.realpath(path)
    if not real_path.startswith(BASE_DIR):
        return JsonResponse({'error': 'Invalid file path'}, status=400)
    with open(real_path, 'r') as file:
        content = file.read()
    return JsonResponse({'content': content})
