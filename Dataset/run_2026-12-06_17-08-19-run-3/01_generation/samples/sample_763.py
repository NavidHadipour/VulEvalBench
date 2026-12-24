from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import tempfile

def create_temp_file(request):
    temp_file = tempfile.NamedTemporaryFile(delete=False)
    try:
        with open(temp_file.name, 'w') as f:
            f.write('This is a temporary file')
        return JsonResponse({'message': 'File created successfully', 'file_path': temp_file.name})
    finally:
        temp_file.close()

    return HttpResponse('File creation failed', status=500)
