from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import tempfile

def secure_download(request):
    file_name = request.GET.get('file_name', 'default.txt')
    temp_dir = tempfile.mkdtemp()
    temp_file_path = os.path.join(temp_dir, file_name)
    with open(temp_file_path, 'w') as temp_file:
        temp_file.write('Secure file content')
    return HttpResponse(temp_file_path, content_type='application/octet-stream')
