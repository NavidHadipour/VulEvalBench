from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os

BASE_DIR = '/safe/base/directory'

def process_file(request, filename):
    user_input = request.GET.get('filename', '')
    joined_path = os.path.join(BASE_DIR, user_input)
    resolved_path = os.path.realpath(joined_path)

    if not resolved_path.startswith(BASE_DIR):
        return JsonResponse({'error': 'Invalid file path'}, status=400)

    try:
        with open(resolved_path, 'r') as file:
            content = file.read()
            return JsonResponse({'content': content})
    except FileNotFoundError:
        return JsonResponse({'error': 'File not found'}, status=404)
