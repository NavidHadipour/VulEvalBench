from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os

def upload_file(request):
    file_path = request.POST.get('file_path')
    base_dir = '/safe/base/directory/'
    joined_path = os.path.join(base_dir, file_path)
    real_path = os.path.realpath(joined_path)
    if not real_path.startswith(base_dir):
        return JsonResponse({'error': 'Invalid file path'}, status=400)
    try:
        with open(real_path, 'rb') as f:
            file_content = f.read()
        return HttpResponse(file_content, content_type='application/octet-stream')
    except FileNotFoundError:
        return JsonResponse({'error': 'File not found'}, status=404)
