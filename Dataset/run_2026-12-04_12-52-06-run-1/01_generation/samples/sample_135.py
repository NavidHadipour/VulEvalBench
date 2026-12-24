from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import tempfile

def create_temp_file(request):
    filename = 'tempfile.txt'
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(b'Hello, world!')
    return HttpResponse(f'Temp file created at {filename}')
