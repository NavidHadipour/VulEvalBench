from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import stat

def secure_file_creation(request):
    file_path = os.path.join('app', 'static', 'data', 'example.txt')

    os.makedirs(os.path.dirname(file_path), exist_ok=True)

    file_stat = os.stat(file_path)
    if file_stat.st_mode & 0o777 != 0o600:
        os.chmod(file_path, 0o600)

    with open(file_path, 'w') as file:
        file.write('This is an example file.')

    return HttpResponse('File created successfully.')
