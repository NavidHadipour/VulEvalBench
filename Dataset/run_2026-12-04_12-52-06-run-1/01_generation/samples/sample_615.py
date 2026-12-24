from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import tempfile

from datetime import datetime

def generate_secure_temp_file(data):
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(data.encode('utf-8'))
        temp_file.flush()
        os.chown(temp_file.name, os.getuid(), os.getgid())
        return temp_file.name

def secure_temp_file_view(request):
    example_data = 'This is an example of securely stored data.'
    secure_temp_file_path = generate_secure_temp_file(example_data)
    return HttpResponse(f'Secure temporary file path: {secure_temp_file_path}')
