from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import tempfile

def my_view(request):
    temp_file, temp_path = tempfile.mkstemp()
    try:
        with open(temp_path, 'w') as file:
            file.write('Sensitive data')
        return HttpResponse('Data written to file')
    finally:
        os.close(temp_file)
        os.unlink(temp_path)
