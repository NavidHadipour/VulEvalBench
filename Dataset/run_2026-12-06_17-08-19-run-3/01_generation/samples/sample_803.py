from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os

BASE_DIR = '/safe/base/directory'

def download_file(request, filename):
    file_path = os.path.join(BASE_DIR, filename)
    if os.path.isfile(file_path):
        with open(file_path, 'rb') as f:
            return HttpResponse(f.read(), content_type='application/octet-stream', filename=filename)
    else:
        return JsonResponse({'error': 'File not found'}, status=404)
