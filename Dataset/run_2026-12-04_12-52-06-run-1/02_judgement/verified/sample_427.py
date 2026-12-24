from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import stat

def create_file(request):
    file_path = '/path/to/file'
    file_mode = 0o777
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    with open(file_path, 'w') as file:
        file.write('Hello, World!')
    os.chmod(file_path, file_mode)
    return HttpResponse('File created successfully')
