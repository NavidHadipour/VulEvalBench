from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import tempfile

import random

def generate_temp_file(request):
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(b'This is a temporary file content.\n')

    return HttpResponse('Temporary file created: ' + temp_file.name)

def secure_temp_file(request):
    fd, temp_file_path = tempfile.mkstemp()
    os.write(fd, b'This is a temporary file content.\n')
    os.close(fd)

    return HttpResponse('Temporary file created: ' + temp_file_path)

if __name__ == '__main__':
    render('index.html')
