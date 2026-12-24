from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import stat

def create_private_file(request):
    file_content = 'Sensitive data'
    file_path = os.path.join('/app/data', 'private.txt')
    with os.fdopen(os.open(file_path, os.O_WRONLY | os.O_CREAT, 0o600), 'w') as file:
        file.write(file_content)
    return HttpResponse('File created with correct permissions')
