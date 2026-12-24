from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import tempfile

def secure_temp_file(request):
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(b'Some data to write to the file')
        temp_file_path = temp_file.name

    os.remove(temp_file_path)

    return HttpResponse('Temporary file created and deleted successfully')
