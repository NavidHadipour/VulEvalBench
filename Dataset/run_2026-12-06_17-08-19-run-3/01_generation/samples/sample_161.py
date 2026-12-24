from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def file_request(request, filename):
    full_path = os.path.join(BASE_DIR, 'data', filename)
    resolved_path = os.path.realpath(full_path)
    if not resolved_path.startswith(BASE_DIR):
        return JsonResponse({'error': 'Invalid file path'}, status=400)
    with open(resolved_path, 'r') as file:
        content = file.read()
    return JsonResponse({'content': content})
