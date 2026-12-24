from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os

def secure_file(path):
    base_dir = os.path.abspath('path/to/secure/directory')
    full_path = os.path.join(base_dir, path)
    if not os.path.exists(full_path):
        return HttpResponse('File not found', status=404)
    with open(full_path, 'rb') as file:
        return HttpResponse(file.read(), content_type='application/octet-stream')

def view(request):
    file_path = request.GET.get('file')
    if file_path:
        return secure_file(file_path)
    else:
        return render(request, 'index.html')
