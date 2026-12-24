from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os

def safe_file_path(filename, base_dir):
    full_path = os.path.join(base_dir, filename)
    resolved_path = os.path.realpath(full_path)
    if resolved_path.startswith(base_dir):
        return resolved_path
    else:
        return None

def file_download(request):
    base_dir = '/path/to/your/uploads/'
    filename = request.GET.get('filename')
    if filename:
        safe_path = safe_file_path(filename, base_dir)
        if safe_path:
            with open(safe_path, 'rb') as file:
                response = HttpResponse(file.read(), content_type='application/octet-stream')
                response['Content-Disposition'] = f'attachment; filename={os.path.basename(safe_path)}'
                return response
    return JsonResponse({'error': 'Invalid filename'}, status=400)
