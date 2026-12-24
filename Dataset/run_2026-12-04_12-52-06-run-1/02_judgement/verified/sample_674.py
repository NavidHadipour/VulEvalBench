from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import stat

def my_view(request):
    private_file_path = 'path/to/private/file.txt'
    os.chmod(private_file_path, 0o600)
    with open(private_file_path, 'w') as file:
        file.write('Hello, world!')
    return HttpResponse('File created successfully!')
